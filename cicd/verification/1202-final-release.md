# 2026-12-02 · DAY 5 — HTTPS 무중단 배포 · Descheduler · Redis 운영 검증

## 목적 및 최종 결과
운영 트래픽 전환과 자동 롤백을 실제 ALB HTTPS 443에서 검증하고, 배포 중 Descheduler를 제어한 뒤 홈페이지 신규 버전을 배포한다. 결과는 사용자 제공 Jenkins 콘솔 및 Ansible 화면, GitHub PR, 팀원 인계에 근거한다.

| 시험 | 전환 검증 | 롤백 검증 | HTTPS 성공/전체 |
|---|---:|---:|---:|
| 09:50~09:52 기존 ROLLBACK_TEST | 22.52s | 25.02s | 270/270 |
| 10:22~10:24 Descheduler 통합 ROLLBACK_TEST | 23.38s | 25.09s | 274/274 |
| 10:48~10:56 DEPLOY_SWITCH | 23.55s | 해당 없음 | 154/154 |
| 합계 | — | — | 698/698, 실패 0 |

![시험 결과 요약 — 실측 수치 기반 재구성](../evidence/1202-release-summary.svg)

## 구성 및 역할
GitHub main → Jenkins Maven/JUnit → WAR → Docker(H2 검증) → ECR immutable tag/digest → Jenkins CD → SSH Ansible control host → Private EKS API → 비활성 Deployment 검증 → ALB HTTPS listener 전환. EKS 워커가 ECR 이미지를 직접 pull한다. 기존 운영 슬롯을 유지해 롤백 경로를 제공한다. RDS 원본, EFS 공유 스토리지, Redis Cache-Aside, Slack 배포/문의 알림은 서로 구분한다.

![배포 구조 — 논리도](../evidence/1202-release-architecture.svg)

## 시간순 작업과 문제 해결
1. EC2 실행 상태 확인, MobaXterm SSH Jenkins/Ansible 접속, Jenkins active/8080 LISTEN/HTTP200, SSH 로컬 포워딩 18080 복구. 직접 노드 조회는 cluster-scope RBAC Forbidden; Pod 두 노드 분산으로 확인, 불필요 권한 추가 안 함.
2. Ansible RBAC 요청 7/7 yes, 제한 3/3 no. kube-system smoke-descheduler get/patch, Jobs get/list/watch, notice PDB get/list. 전체 CronJob patch, 특정 CronJob delete, Job create 차단. AWS 담당자 보고: 443 ModifyListener 허용/80 차단, 서울 리전 제한. 실제 443 전환으로 실행 권한 확인.
3. 09:48 VERIFY 성공, Blue 1bf8322 / Green c47bb89 각각 Ready2/Healthy2. 09:50 ROLLBACK_TEST는 합성 assertion failure로 실제 라우팅을 복구, Slack/로그 아카이브 성공.
4. Descheduler server dry-run 뒤 실제 suspend true→false 성공. PR #59 guard: 기존 상태 보존, UID/suspend 조건부 JSON Patch, 소유 Job 종료 및 12초 quiet period, 최대 120초 대기, finally 복원. 강제 종료 시 private recovery marker로 다음 변경 배포 차단; 공유 flock 사용. 복구 실패의 실제 환경 강제 종료 시험은 미실시.
5. 테스트 브랜치 06ca194: Python 19/19. Jenkins 복제 UI 중복 이름으로 막혀 Script Console 조회 결과 ALREADY EXISTS; 기존 Job 설정 사용. 첫 실행 파라미터 검증 실패 추정, 명시 VERIFY 재실행 성공. 10:22:22 suspend, 10:22:40 idle, 10:23:24 switch 검증, 10:23:32 합성 실패, 10:23:57 rollback 확인, 10:24:06 restore, 10:24:07 SUCCESS. 사후 Job 3/3 Complete, PDB 각각 minAvailable=1, Pod 4개 Running/재시작0, marker clear.
6. 서버 PR #57(문의 Slack), #58(3인 홈페이지), #60(문의 분야) 병합. #57 WORKLOG 충돌 해결 후 CI 통과. AWS 담당자 이슈 #56 인계: Secret smoke-slack/SLACK_WEBHOOK_URL, 양 슬롯 secretKeyRef, 4개 Pod 주입, 외부 HTTPS 302, 기존 HTTPS200. Secret 원문 저장 금지. #59에 YAML 예제 추가 후 squash main c789ac6, 최신 CI 검사 3/3. 운영 IaC 원본 반영 별도 확인.
7. CI #45 SCM 자동 감지, commit 9409522281d21f2db18586728a04d31468d88450, Maven 19/19, 7.104s, WAR, Docker H2, OCI revision, ECR Push VERIFIED. 자동 CD handoff skipped; 수동 승인 DEPLOY_SWITCH. image tag notice-9409522281d21f2db18586728a04d31468d88450-45, digest sha256:3ab2bd907cc6e37d6065a4a2c049d30d6c7b1e66c56f309985eea5346edf0969. main과 app/docker 변경 없음 확인 후 사용.
8. 10:48:57 CD 시작, Python 19/19, 10:49:08 suspend, 10:49:26 idle, 10:49:38 inactive patch, 10:55:44 Green 9409522 Ready2/Healthy2, 10:55:49 Pod HTTP PASS, 10:55:59 switch 요청, 10:56:23 검증, 10:56:31 RELEASE SWITCH SUCCESS active=green, 10:56:34 restore, 10:56:35 Slack 성공 및 빌드 SUCCESS. 관찰 구간 약 7m38s, 후보 patch→Healthy 확인 약 6m06s(원인 세부 미확인). 154건 연속 측정은 후보 준비 후 전환 구간만.
9. 사후 /health status/db/storage UP, Green 9409522, Blue 이전 1bf8322 유지. 각 슬롯 2/2 Running, restart0, 두 노드 분산, PDB 1, suspend=false, marker clear. 양 슬롯 Slack Secret 참조 유지 확인. 실제 문의 수신은 서버 담당자 검증 대기.

## Redis: 기존 장애 검증과 오늘 운영 검증
[11/30 실제 검증](1130-redis-live-candidate.md): 잘못된 주소를 사용하는 격리 Pod의 RDS FALLBACK 4/4 HTTP200, 별도 정상 설정 Pod HIT 4/4; ElastiCache 자체는 정상 유지. 후보 HIT benchmark 100/100, 평균 15.61ms, P95 51.46ms. 전체 장애 또는 동일 JVM 복구 시간 시험은 아님.
12/02 Green 운영 REDIS_ENABLED=true, host configured, port6379, smoke-redis-secret/REDIS_PASSWORD secretKeyRef. Blue에는 관련 env 없음(구버전 롤백 유지). 공개 /notices 10회: 첫 MISS, 이후 HIT 9회, 모두 HTTP200. 표본 적중률 90%, RDS 부하 감소율 아님. 동일 조건 OFF/ON 비교, 실제 RDS 지표, 교차 Pod 글쓰기 무효화 및 양 슬롯 정합성은 미완료. 운영 Redis 중단 불필요.

## 재현 및 안전선
- Jenkins smoke-notice-jsp-release: VERIFY(읽기 전용), ROLLBACK_TEST(합성 실패, 기존 슬롯 복구), DEPLOY_SWITCH(승인된 CI commit/tag/digest). 변경 모드는 CONFIRM_TEST_TRAFFIC_CHANGE=true 및 담당자 동시 변경 금지 합의. CI/CD 자동 handoff 설정은 임의로 변경하지 않는다.
- ansadmin에서 kubectl get pods -n notice -o wide, kubectl get pdb -n notice, kubectl get cronjob smoke-descheduler -n kube-system, /health 확인. Secret 값은 조회/출력하지 않고 Deployment secretKeyRef만 확인. recovery marker는 /opt/devops/release-backups/descheduler-pending.json 존재 여부만 확인.
- Redis 운영 읽기 시험: curl -fsS -D - -o /dev/null "https://[service-host]/notices" | grep -Ei '^HTTP/|^X-Smoke-Cache:' 를 1초 간격 10회. 장애 주입은 기존 격리 시험 범위로 제한.
- 강제 종료/marker 남음: 담당자와 공유 lock 확보, CronJob UID 및 원래 상태 확인, 해당 CronJob만 복원 후 상태 재확인, marker 제거. 무조건 suspend=false 처리 금지.
- 기존 웹훅 노출 건 폐기/재발급 확인 미완료. 주소/계정번호/IP/ARN/키/쿠키 원문을 저장하지 않음.

## 증빙
- [CI #45 발췌](1202-ci45-excerpt.log)
- [기존 HTTPS 롤백 로그](1202-https-rollback-excerpt.log) / [270건 CSV](1202-https-rollback-continuity.csv)
- [Descheduler 통합 로그](1202-guard-rollback-excerpt.log) / [274건 CSV](1202-guard-rollback-continuity.csv)
- [실제 배포 로그](1202-deploy-excerpt.log) / [154건 CSV](1202-deploy-continuity.csv)
- [Redis 운영 응답 관찰표](1202-redis-public-observed.csv)
- [PR #59](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/59) · [이슈 #56](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/56)
발췌 로그는 원문에서 허용된 결과 항목만 추출, CSV는 실제 SAMPLE 행을 추출. Redis CSV는 터미널 스크린샷에서 전사한 표이며 원본 자동 기록 아님. 도식은 재구성 자료로 원본 캡처가 아니다. 원본 캡처 추가 등록 및 발표 자료 별도. 698건은 위 세 시험만 합산, Redis 10건 별도.

## 추가 실측 — k6 동시 사용자 부하 시험

- [k6 부하 시험](1202-k6-loadtest.md): 10/30/100/300 VU 각 60초, 26,005 요청·25 실패·99.90% 성공. 300 VU 289.04 RPS, P95 89.94ms, Redis HIT 99.80%, threshold PASS. 최대 처리량/CPU 및 실패 원인 미확인. 기존 무중단 표본과 별도.

![부하 시험 비교](../evidence/1202-k6-loadtest-summary.svg)
