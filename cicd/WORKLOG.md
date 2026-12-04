# CI/CD 작업일지 · 강찬영

최신 항목이 맨 위. 항목마다 **확인한 결과(직접 실행·관찰한 것만) · 막힌 부분 · 다음 작업 · 증빙**을 남긴다. 캡처는 민감값을 가린 사본만 [evidence/](evidence/)에 둔다.

## 2026-12-03 · DAY6 — CI/CD 발표 자료 및 공동 부하 시험 정리

- **확인한 결과** — CI/CD 발표는 배포 중 서비스 유지, 운영 버전 추적, 후보 기능 검사, HTTPS 전환·자동 복귀 순으로 구성했다. 공동 부하 시험은 시험 설계·장애 분석·개선 배포·재검증(강찬영), AWS 지표·DB 연결 한도 확인(이우빈), 앱 코드 개선 PR #63(이준호)으로 기여를 표시했다.
- **남은 확인** — 팀 결과보고서에서 Slack 수신·전달을 공통 운영 알림 항목으로 모으기로 했다. 팀 통합본 적용 상태와 Fedora 시연의 실제 원격 커밋은 확인 대기다.
- **근거** — [발표 구성·수치 대조](../docs/presentation/cicd-day6-presentation-review.md) · [12/03 일지](../docs/daily/1203.md) · [마스킹 캡처 색인](evidence/1202-afternoon-screenshot-index.md). 배포·부하 수치는 이전 실측 기록에서 인용했다.

## 2026-12-02 · DAY5 오후 — 대표 트러블슈팅 및 부하 시험 종료

- [상세](verification/1202-performance-final.md) · [CSV](verification/1202-performance-observed.csv) · [CI50](verification/1202-ci50-excerpt.log) · [발표 가이드](../docs/presentation/cicd-day5-storyboard.md). PR63 병합, 25/25 테스트, ECR digest, Blue 72c29ee 운영; Redis env 복구 및 양쪽 DB_POOL_MAX=4. 500m/1000m A/B 및 500m 복원. 1,000 VU 503 4,618→0, P95 1550→200.73ms, 1,500 VU 60초 PASS(83,183건), 2,000 VU 12초 FAIL(636 status0), 최종 health UP/Pod4 restart0. 원인 미확정/팀원 보고/실측을 구분. 설정 정합성 사전 검사 미구현, 추가 시험 종료. 점수 임의 변경 없음.

## 2026-12-02 · DAY5 실제 HTTPS 배포·Descheduler·Redis 운영 확인

- [상세 실측·재현·증빙](verification/1202-final-release.md): RBAC 7/7 허용·3/3 제한, HTTPS rollback 270/270, guard rollback 274/274, 실제 DEPLOY_SWITCH 154/154, 총698/698 실패0. 전환 23.55s, 통합 롤백 25.09s. PR59 main 병합, Python19/19, CI45 Maven19/19·ECR 성공. Green 9409522 운영, Blue standby, Pod4 Ready/restart0, PDB/Secret 유지 및 marker clear. 운영 Redis MISS1/HIT9 HTTP200; 11/30 격리 fallback4/4 별도. 문의 알림 수신·동일조건 성능 비교·강제 종료 시험 미확인. 이정표 점수 임의 변경 없음.

- [k6 부하 시험](verification/1202-k6-loadtest.md): 10/30/100/300 VU 각 60초, 26,005 요청·25 실패·99.90% 성공. 300 VU 289.04 RPS, P95 89.94ms, Redis HIT 99.80%, threshold PASS. 최대 처리량/CPU 및 실패 원인 미확인. 기존 무중단 표본과 별도.

## 2026-12-01 · HTTPS CI/CD 인계 및 실제 Jenkins VERIFY 성공

- [DAY4 상세 실측·재현·운영 인계](verification/1201-https-handoff.md): Cloudflare → Route 53 notice 서브도메인, ACM, ALB 80→443 301 및 실제 HTTPS 200, DB/Storage UP. 루트 도메인 오검증 해결. 두 워커 Blue/Green 각 1개 분산 확인.
- [PR #52](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/52) 6개 파일 HTTPS 대응, Python 12/12, GitHub Actions 3개 success, main squash 2e5db77. Ansible 실제 VERIFY 성공(양쪽 Ready2/Healthy2). Jenkins 관리 접속은 SSH local forwarding으로 복구(내부 8080 정상, 외부 실패 원인 미확정).
- 15:42:36~58 Jenkins 실제 VERIFY SUCCESS, 약 22초, Blue 1bf8322 / Green c47bb89, 로그·fingerprint·Slack 성공. 라우팅 변경 없음. NOTICE_AUTO_DEPLOY=false / NOTICE_AUTO_PUBLISH=true 유지.
- AWS 담당 보고: ASG Ready 38초·기존 노드 제거 95초·HTTPS 294/294, Descheduler 0.37.0/PDB 및 신규 배포 없는 재분산 성공. 담당자 보고와 직접 검증 구분. RBAC 재확인에서 kube-system CronJob/Job 및 notice PDB 조회 제한, 이름 한정 권한·정확한 namespace 미확인.
- 남은 작업: Descheduler 최소 권한 인계/중지·복원 연동, 실제 HTTPS 전환·롤백, Redis 동일조건 OFF/ON 및 무효화·운영 적용, CloudFront FILE_BASE_URL, 개인 SecretAdmin 회수 확인, 자동 handoff 재개. GNS3 VPN 완료 증빙 미확인. 기존 이정표 근거 보강, 별도 점수 임의 추가 없음.

## 2026-11-30 · Redis 실제 AWS 연동 및 격리 Fallback 검증 성공

- [실측 발췌 및 한계](verification/1130-redis-live-candidate.md): Green ON HIT 8/8, 100건 benchmark 전부 HIT, 평균 15.61ms P95 51.46ms, 실패0. 격리 잘못된 endpoint FALLBACK 4/4, 별도 정상 설정 HIT 4/4. 두 임시 Pod 삭제 요청 성공, Blue/Green spec 및 ALB unchanged. 실제 캐시 서비스 중단/동일 JVM 복구 미시험. 12/1 동일 조건 OFF 비교·RDS 부하·실제 무효화·양 슬롯 정합성·운영 전환 승인 별도.

## 2026-11-30 · Redis 실제 후보 baseline 검증

- [실측 및 측정 절차](redis/README.md): Secret 주입 TLS PONG, AWS 담당 SG/임시 exec 회수 확인, PR42·43 병합, CI #28 JUnit16/16·ECR 성공·자동 handoff skip. Green baseline Ready/Healthy2, HTTP200 DISABLED 8/8, Blue unchanged. enabled patch 이후 최종 결과 미확인. 성능 측정 도구 추가, 실제 표본 미수집. 개인 SecretAdmin 회수 및 운영 전환은 별도.

## 2026-11-30 · Redis 연결 및 fallback 추가 검토

- [Redis 실측 및 제안](redis/README.md): Redis 단일 노드 Available, EKS TLS/AUTH PONG, SET/GET/TTL52/DEL1/GET nil, 테스트 Pod 삭제, 기존 Secret patch 확인. 실제 앱 인증과 SG source 검증 미완료. Cache-Aside 코드와 TLS 격리 시험은 draft 제안; 운영 변경/병합 없음.

## 2026-11-30 · 실제 CI/CD 전체 자동 연쇄 실측 성공

- [자동 SCM→CI #25→실제 JSP release 로그](verification/1130-full-cicd-auto-release.md): 12:58 실제 자동 연쇄 SUCCESS: SCM→CI #25→JSP release, Blue 신규 1bf8322 patch·Ready2/Healthy2·기능 PASS, Green→Blue 전환 21.97초, HTTP 148/148·실패0, CSV/로그 아카이브, Slack 발송 성공. 하위 잡 약 6분57초(상위 CI 제외). 이전 합성 롤백 262/262와 별도 실측. 상위 #25 콘솔/해시 세부 및 워커 장애·HTTPS·시험 데이터 정리 별도.
- README 자동 집계 CI/CD 8/8 (100%), 팀 21/32 (65.6%) 확인. 신규 시험은 이정표 추가 점수가 아니라 완료 근거 강화.

## 2026-11-30 · 실제 JSP 자동 전환·복귀 실측 성공

- [실제 Jenkins 로그 및 샘플 집계](verification/1130-jsp-live-rollback.md): 12:43 실제 JSP Jenkins ROLLBACK_TEST SUCCESS: Green→Blue 21.69초, 합성 실패→Green 자동 복귀 23.93초, HTTP 262/262(실패0), CSV·로그 아카이브, Slack 발송 성공. CICD4 실행 근거 등록. 전체 Git→CI→DEPLOY_SWITCH 자동 호출 및 신규 후보 배포 실측은 별도; 워커 장애·HTTPS·테스트 데이터 정리 미확인.
- 12:39 빈 Candidate 변수 오류는 PR #37 해결, 실패 Slack 발송 성공. 재실행 12:42~12:43 SUCCESS.

## 2026-11-30 · 실제 첨부파일·최초 전환·Blue 배포/AZ 분산

- [실측 화면 정제 기록](verification/1130-jsp-attachment-and-first-switch.md): 신규 ZIP 교차 Pod SHA PASS, Green 최초 ALB 전환 성공(직후 404 1회), Blue CI #18 실제 JSP rollout 성공, 새 Blue/Green 각각 두 워커 분산 확인. AWS 담당자 /health 양쪽 적용 및 CloudWatch 7개 보고.
- 실제 JSP 통합 release 잡/CI handoff 코드 추가. 실행 전 승인 필요, 자동 handoff 기본 비활성. 자동 롤백 및 연속 요청 실제 Jenkins 검증 대기. Green 배치 정책은 비활성일 때 적용. 테스트 게시글 정리 별도.

## 2026-11-30 · Slack 배포 알림

- Jenkins 연결 테스트 smoke-slack-test #4 성공, 10:47 KST #smoke-alerts에서 같은 빌드 번호의 메시지 수신 확인.
- [PR #34](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/34)에 CD DEPLOY 및 Release SWITCH/ROLLBACK_TEST 성공·실패 알림 추가. 메시지 형식 두 건은 모의 응답으로 검증.
- 다음 승인된 배포에서 해당 Jenkins 잡의 SCM 브랜치 적용 및 최종 결과 알림 수신 확인.

## 2026-11-30 · 실제 JSP CI/ECR 및 Green 기능 검증

- [CI #18](verification/1130-notice-ci-build-18-auto.log): main SCM 자동 시작, JSP 1.1.0, JUnit 8/8, Maven 5.918초, WAR, Docker/H2, ECR digest 검증 성공. 기존 #8 수동과 구별.
- [Green 검증](verification/1130-green-functional-check.md): 실제 JSP 66d6544, 두 Pod health200·DB/storage UP, 공지14건, 기존 첨부 SHA 일치, 교차 Pod CRUD 201/200/204/404 성공 회수 기록. 마지막 Blue100/Green0, 양쪽 TG Healthy2. 원본 콘솔 미확보 범위 표시.
- AWS DAY3 인계: 예약 동기화 24초 및 CloudFront/OAC 보고, CronJob 현재 정지, 도메인/ACM/ALB HTTPS 대기. FILE_BASE_URL 적용 보류.
- Slack #4 연결 성공 및 #34 병합 완료. 실제 배포 메시지 검증만 남음.
- 다음: 신규 첨부, 승인된 첫 실제 Green 전환→Blue 업무 앱 교체, 동적 CD/Release, 실제 업무 전환/복귀/연속 요청 실측. [DAY3](../docs/daily/1130.md).

## 이정표 현황

| 이정표 | 내용 | 구현 | 실행 | 근거 |
| --- | --- | :---: | :---: | --- |
| CICD1 | Jenkins 테스트·WAR 빌드 | 구현 완료 | 실제 JSP main SCM 자동 CI #18 성공 | [CI #18](verification/1130-notice-ci-build-18-auto.log) · [CI #6](verification/1127-notice-ci-build-6-auto.log) |
| CICD2 | Docker 이미지 · ECR 등록 | 구현 완료 | 실제 JSP #18 자동 ECR 등록 및 digest 검증 성공 | [CI #18](verification/1130-notice-ci-build-18-auto.log) |
| CICD3 | Ansible 후보 배포 · 상태 검사 | 후보 배포 구현 및 실제 Green 기능 확인 | 실제 Green health·TG·RDS/EFS·교차 Pod CRUD 확인 | [Green](verification/1130-green-functional-check.md) · [CD #4](verification/1127-notice-cd-build-4-deploy.log) |
| CICD4 | 검증 후 전환 · 자동 롤백 | 실제 JSP 통합 구현 | 실제 JSP 자동 전환·복귀 262/262 및 전체 자동 연쇄 148/148 | [전체 자동 연쇄](verification/1130-full-cicd-auto-release.md) · [실제 JSP 실측](verification/1130-jsp-live-rollback.md) · [기존 정적 실측](verification/1127-alb-continuity-summary.md) |

---

## 2026-11-27 · DAY 2 오후 인계 및 실제 Green 후보 (17:24 기준)

- [DAY2 회의·상세 작업 기록](../docs/daily/1127-meeting.md) · [오후 실측 정제 로그](verification/1127-day2-afternoon.log)
- #22 운영 UID/GID 1500 병합, main 수동 CI #8 30초, JUnit 8/8, Maven 6.084초, ECR digest 대조 성공. 17:15 Plan 19초, 20 tests, Blue 활성/Green 비활성 확인.
- RDS/EFS/S3 이관 완료 및 해시 일치, Secret 3개 및 PVC get 허용은 AWS 담당자 인계 보고. Secret 값 미기록. FILE_BASE_URL 미설정 유지.
- #23 SNS 알림 초안: 제목 및 본문 첫 줄 동일 [배포], 실제 SNS·SQS·메일 검증 대기.
- #25 5 tests 및 server dry-run 성공, 실제 Green patch 적용 화면 확인. 최종 rollout/TG 결과는 미확인. ALB 변경 요청 없음. 실제 업무 앱 검증 및 전환은 후속 작업.
- Poll SCM main 최신 자동 빌드 미확인; #8은 수동. 공식 실행 근거는 현재 검증 범위만 유지. 원본 PNG/CSV 바이너리 업로드는 미완료.

---

## 2026-11-27 · DAY 2 오후 최종 앱 및 EFS 인계 / 저장소 정리

**확인한 결과**
- 레퍼런스 앱 SCM 자동 CI/ECR [#6](verification/1127-notice-ci-build-6-auto.log). EKS Blue/Green 정적 후보 갱신 [CD #4](verification/1127-notice-cd-build-4-deploy.log), ALB 전환 및 합성 실패 복귀 [Release #5](verification/1127-notice-release-build-5-rollback.log).
- [연속 HTTP 시험](verification/1127-alb-continuity-summary.md): 180초 341/341 성공, 실패 0, Blue 301/Green 40. 전환 확인 20.23초, 복귀 확인 21.56초(실제 업무 RTO가 아님).
- [동적 Plan #2](verification/1127-notice-plan-build-2.log), [CI→Plan parent](verification/1127-notice-handoff-build-2.log)/[child](verification/1127-notice-plan-build-3-upstream.log) 자동 호출 99초. [Plan #5](verification/1127-notice-plan-build-5-functional.log) 격리 H2 실제 HTTP CRUD 22초, 전체 39초, Python 19/19.
- 최종 앱 JSP/boarddb PR #21 병합(0563779), 최신 PR head b21719b 기존 검증기 호환 성공. [최종 호환성 시험](verification/1127-pr21-final-compatibility.log).
- AWS 담당자 EFS RWX Bound/Retain 및 cross-AZ 파일 생성·조회·수정·SHA-256 일치 보고. 앱 자체의 실제 EFS 접근 미검증. [인계](kubernetes/NOTICE-PROD.md).
- PR #18/#19 병합 완료. PR #20은 최신 JSP main 기반으로 정리하며 UID/GID 이미지 및 운영 렌더러는 미검증 초안으로 구분한다. 정식 CI 자동 Plan 및 실제 배포는 활성화하지 않음.

**남은 작업** — 최종 main CI/ECR 자동 실행 증빙, UID/GID 1500 이미지 격리 시험, RDS boarddb 및 Secret/공용 PVC 인계, 실제 동적 CD/Release 통합, 두 실제 앱 버전 전환·복귀, 첨부 및 데이터 이관 무결성, 장애 시험. [이미지 색인](evidence/2026-11-27/README.md)은 등록, PNG 원본 바이너리 및 연속 요청 CSV는 미등록. 기존 성공 Job 재실행 불필요.

---

## 2026-11-27 10:35 KST · DAY 2 중간 저장

**확인한 결과** — 실제 공지 앱 Jenkins #1~3 수동 실행 SUCCESS, Java 17, JUnit 10/10, Docker H2 및 ECR Push/Digest 검증. Ansible → EKS Private API, namespace RBAC, 정적 테스트 앱 Blue/Green create-only 배포(2 Deployment, 2 Service, 4 Pod Running, 두 워커 분산), Port Forward 권한 수정 후 HTTP 200 test-v2/test-v3, Jenkins 서비스 계정 원격 조회 성공.

**막힌 부분** — 실제 업무 앱의 SCM 자동 실행 및 ECR 자동 실행 검증, RDS/EFS, 실제 후보 업데이트 CD, ALB 전환·자동 복귀 미검증. AZ 라벨 별도 확인. 기존 리소스 재생성 금지. PR #13은 중간 저장 Draft로 유지한다.

**증빙** — [DAY 2 상세 관찰 기록](verification/1127-day2-midpoint.md) · [Build #1](verification/1127-notice-ci-build-1.log) · [Build #2](verification/1127-notice-ci-build-2.log) · [Build #3](verification/1127-notice-ci-build-3.log). 마스킹 캡처 PDF/ZIP 별도 준비, 바이너리 업로드 대기.

---

## 2026-11-26 · 팀 앱과 CI/CD 작업 통합 (PR #12)

**확인한 결과** — PR #10(DB), #8(레퍼런스 공지 앱), #9(회사 소개) main 병합 확인. [App build](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/actions/runs/45773618799) build 및 mariadb 작업 성공 확인. 정적 테스트 앱의 Jenkins Build #8 증빙과 실제 공지 앱 Actions 증빙은 구분한다.

**막힌 부분** — 실제 공지 앱 Jenkins 빌드 및 ECR 이미지 검증, EKS/ALB 연동, DB 주소 확정은 미완료. [인계 이슈 #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11) 참조.

**다음 작업** — 기존 smoke-cicd Job/브랜치 유지. main 기반 공지 앱용 별도 Job에서 Java 17/WAR 빌드부터 확인. EKS 초기 매니페스트는 테스트 앱 전용이며 자동 운영 배포 금지.

---

## 2026-11-26 (목) 16:30 · 앱을 이준호 DB 스키마(smoke_board)에 맞춤 (PR #8, #10)

**확인한 결과**
- 이준호 `server/db/smoke_board.sql`을 PR #10으로 올림(내용 그대로).
- 앱 테이블·컬럼·분류 값을 이 스키마와 같게 바꾸고, 관리자 로그인을 `admin_user`(bcrypt)로 변경.
- Actions `App build` → `mariadb` 작업(커밋 `540ee16`): MariaDB 10.11에 SQL 적용 → 분류별 2건씩 8건, 앱을 prod 프로필(스키마 검증)로 기동 → `/health` `"db":"UP"`, 샘플 글·도면 분류 조회, 검증 글 `is_check=1`로 저장되고 `v_migration_check` 건수 8 유지, 관리자 bcrypt 1건 생성 확인. 단위 테스트 10건 통과.

**막힌 부분 · 확인 필요**
- SQL의 서버 주소(`10.10.40.10`, 앱 계정 `10.10.30.%`)와 `docs/architecture/ip-plan.md`(`10.0.40.10`, `10.0.30.0/24`)가 다름 → 강민서·이준호 확인. CI는 별도 CI 전용 계정으로 확인함.

**다음 작업** — 병합 순서 #10 → #8 → #9. Jenkins EC2 준비되면 CICD1 실제 실행.

---

## 2026-11-26 (목) 15:00 · 빌드 대상 앱(해든정밀 공지·자료실)과 CI 빌드 검사 (PR #8)

**확인한 결과**
- 수행계획서상 ㈜스모크 = 수행사(우리 팀), 고객사는 이름 미정 → 가상 고객사 **해든정밀㈜**(정밀 가공 부품 제조)로 정함.
- `app/` 인계표 6항목이 모두 "확인 대기"였고 원본 앱 소스가 없어 CICD1이 빌드할 대상이 없었음 → Spring Boot 3.3 WAR 레퍼런스 앱을 `app/`에 작성.
- GitHub Actions `App build`(PR #8, 커밋 `6a87d7e`)에서 Jenkinsfile과 같은 `mvn -B -ntp clean package` 통과: 테스트 8건 성공, `target/notice.war` 생성.
- 같은 실행에서 WAR를 띄워 `/health` → `"status":"UP"`, `/notices` 200, 검증 API 작성→조회→무토큰 401→삭제 통과.
- 이 작업 환경에서는 Maven Central·Docker Hub 접근이 막혀 로컬 빌드·이미지 빌드는 하지 못함. 빌드 확인은 Actions 결과만 근거로 씀.

**막힌 부분 · 확인 필요**
- 이준호에게 원본 공지 앱이 실제로 있는지 확인 필요. 있으면 스키마 차이 비교 후 이 앱을 바꾸거나 맞춘다.
- Redis 캐시·S3/CloudFront 첨부 제공은 아직 없음(첨부는 NFS·EFS 경로) → 이우빈과 범위 결정.
- `cicd/docker/Dockerfile` 초안은 미빌드.

**다음 작업**
- Jenkins EC2(이우빈 인계) 준비되면 CICD1 실제 실행 → 콘솔의 `commit=`·테스트 결과·WAR SHA-256 캡처(가린 사본).
- CICD2: Dockerfile 빌드 → ECR push(태그 = 커밋 SHA 7자리).
- Jenkins Credentials에 `CHECK_TOKEN` 등록 → CICD3 검증 단계에서 `/api/check/notices` 호출.

**증빙** — PR #8 Actions `App build` 실행 요약(health JSON, WAR SHA-256)

---

## 2026-11-26 16:14 KST · Build #8 Ansible까지 자동 연동 성공

**확인한 결과** — SCM 변경 자동 감지, Git SHA `97861a363d9ff5a483b94cd5407b21d5ebd60c3b`, Maven 3.465초, JUnit 1건 통과, WAR 및 Docker linux/amd64 이미지, HTTP 200, ECR Push 및 Digest 검증, Jenkins Job에서 원격 Ansible 플레이북 6개 작업 성공(ok=6 changed=0 failed=0 skipped=0), 배포 계정 및 IAM 역할 검사 성공. 16:14:10~16:14:31 KST 로그 구간 약 21초. Build #7에서 Ansible when 조건으로 생략된 문제는 Build #8에서 해결됨.

**막힌 부분** — EKS 클러스터·버전·Access Entry/RBAC 및 실제 공지 앱 인계 대기. ALB 제어 방식 및 대상 그룹 미확정. EKS 배포/트래픽 전환 실적은 아직 없음.

**이번에 작성한 것 (실행 전)** — [초기 Blue/Green 매니페스트](kubernetes/notice-slot.yaml.j2), [Ansible 초기 배포](ansible/bootstrap-smoke.yml), [변수 예시](config/bootstrap-smoke.vars.example.yml), [실행 가이드](kubernetes/README.md). 기본 server dry-run, 명시적 승인 시 create-only. 기존 자동 CI 파이프라인에 EKS 배포를 연결하지 않음. 초기 자원 수치는 제안값. ALB 전환과 후보 업데이트는 실제 트래픽 상태를 확인한 뒤 별도 구현한다.

**증빙** — [Build #8 정제 로그](verification/smoke-test-build-8-ansible.log).

---

## 2026-11-26 · Ansible EC2 인계 및 Jenkins 원격 실행 검증

**확인한 결과** — 사용자 제공 터미널 화면: Jenkins에서 Ansible 사설 SSH 22 통신 성공, SSH Gateway 접속 성공. Ubuntu 24.04.5 LTS x86_64, 호스트명 smoke-ansible, KST, RAM 909MiB, Swap 2GiB, 루트 파일시스템 약 14G. Ansible Core 2.16.3, Python 3.12.3, Git 2.43.0, AWS CLI 2.42.4 설치 및 localhost ping 성공. ansadmin 계정과 /opt/devops 생성, Jenkins 전용 ED25519 공개키 등록 및 호스트 지문 대조, BatchMode=yes/StrictHostKeyChecking=yes 무인 SSH 성공. Jenkins 서비스 계정에서 원격 Ansible ping SUCCESS/pong 및 AWS STS assumed-role smoke-ansible-role 확인.

**막힌 부분** — eks:ListClusters AccessDenied (필수 배포 권한은 아님). 실제 클러스터명·버전, eks:DescribeCluster, Access Entry 및 RBAC 검증 대기. Jenkins Job 자체에서 원격 플레이북 실행은 아직 미검증. 실제 공지 앱 및 ALB 전환도 미검증.

**다음 작업** — 테스트 전용 원격 플레이북을 추가하고 Jenkins 환경 변수 SMOKE_ANSIBLE_HOST 및 SMOKE_ANSIBLE_CHECK=true를 설정한 뒤 실행 검증한다. 기본 비활성화. EKS 리소스를 변경하지 않으며 실제 관리 주소·키·계정 식별자는 저장소에 기록하지 않는다.

**증빙** — [Ansible 원격 실행 관찰 기록](verification/ansible-remote-check.log).

---

## 2026-11-26 14:11 KST · ECR 자동 Push 검증 완료 및 CD 인계 설계

**확인한 결과** — 사용자 제공 Build #5 전체 콘솔에서 SCM 변경 자동 실행, SHA `32233749f3ae7ebf9cbc03b1b4d58ca6bb17a4b1`, JUnit 1건 통과/실패 0건, Maven 3.799초, Tomcat HTTP 200, ECR 자동 로그인·Push 및 Digest 대조, ecr-image.txt 및 WAR·SHA-256 아티팩트 보관, 12:26:27 KST SUCCESS 확인. 별도 ECR 조회 화면에서도 동일 태그와 Digest 확인. 12:26:09~12:26:27 로그 구간 약 18초.

**막힌 부분** — 실제 공지 앱 인계표 미확정. Ansible EC2, EKS, IAM Access Entry, ALB 전환 방식은 구축 확인 전. 관리 인증 강화 및 최소 권한 검증도 남음. 테스트용 정적 WAR의 성공을 실제 앱 통합이나 무중단 배포 성공으로 간주하지 않는다.

**다음 작업** — [Ansible/EKS 인계 및 블루그린 협의안](ansible/HANDOFF.md)에 우빈 씨와 합의할 EC2·SG·IAM·Kubernetes·ALB 조건을 정리했다. Ansible 접속 검증 → 후보 배포 및 상태 검사 → 전환·복귀 및 연속 요청 실측 순서로 작업. 실제 앱 인계 후 별도 검증.

**증빙** — [Build #5 콘솔 발췌 및 ECR 조회](verification/smoke-test-build-5-ecr.log).

---

## 2026-11-26 · Docker 자동 빌드 및 ECR 수동 Push 성공

**확인한 결과** — Jenkins 사용자 hello-world 성공. Build #3 사용자 제공 콘솔: SCM 자동 실행, SHA `7683373495abb6cfab7cbb2df46339cb2d83bb01`, JUnit 1건 통과, Maven 4.307초, linux/amd64 이미지 생성, Tomcat 10.1.62 기반 HTTP 200, 아티팩트 보관, SUCCESS (12:20:41 KST). AWS CLI 2.42.4, EC2 IAM 역할 기반 STS 인증과 ECR 조회 성공. 사용자 제공 화면에서 12:22:36 KST 테스트 이미지 수동 Push 및 ECR 조회 digest 일치 확인.

**막힌 부분** — 실제 공지 앱 인계 및 ECR 자동 Push 실행 검증 전. 관리 인증 강화와 IAM 최소 권한 확인 필요.

**다음 작업** — ECR 자동 Push 단계는 기본 비활성화. 관리 인증 강화 후 Jenkins 환경 변수로 명시적으로 켜고 실제 자동 Push와 digest 대조를 검증한다. 운영 태그와 분리된 test-SHA만 사용한다.

**증빙** — [Build #3 및 ECR 수동 Push 발췌](verification/smoke-test-build-3-ecr.log).

---

## 2026-11-26 · Poll SCM 자동 빌드 성공 및 Docker 기반 준비

**확인한 결과** — 사용자 제공 Jenkins Build #2 화면: 12:14:09 KST, Started by an SCM change, revision `efd84d33bbbabfed4e114707147127468e1b489c`, SUCCESS, 소요 12초, WAR 및 해시 아티팩트, 테스트 실패 없음. Docker Engine 29.10.1, Buildx 0.39.1, 서비스 active 및 root hello-world 성공. Jenkins docker 그룹 등록, Jenkins 재시작, Jenkins 사용자 docker ps 정상.

**막힌 부분** — Jenkins 사용자 hello-world 재확인 및 이미지 빌드 실행 결과 미확인. 실제 앱과 ECR URI·IAM 인계 대기.

**다음 작업** — 테스트 전용 Dockerfile과 이미지 빌드/HTTP 검사 스테이지 추가. ECR에 아직 push하지 않는다. 실제 앱의 Tomcat 버전은 서버 담당자와 별도 합의. Docker 그룹은 root 수준 권한이므로 신뢰된 브랜치만 빌드하고 관리 접속 및 IAM 권한을 제한한다.

**증빙** — [Build #2 화면 관찰 기록](verification/smoke-test-build-2.log).

---

## 2026-11-26 · 테스트 WAR 수동 빌드 성공

**확인한 결과** — 사용자 제공 Jenkins 콘솔에서 Build #1, checkout SHA `53c07cb3fb098d868e8eff0fe311e65bfcfd18a8`, Maven 13.930초, JUnit 1건 통과, WAR 1608 bytes, 아티팩트 보관 및 fingerprint, Finished: SUCCESS 확인 (12:10:11 KST). Ubuntu 24.04.5 LTS x86_64, Java 21, Maven 3.8.7, Git 2.43.0, Swap 2 GiB, Jenkins 2.580.3. 플러그인 미러 연결 시간 초과는 공식 Plugin Manager 및 대체 아카이브 서버를 이용해 필수 플러그인을 복구했다.

**막힌 부분** — 실제 공지 앱 미인계. 마지막 요약의 commit=null은 명시적 Git SHA 환경 변수로 수정했다(실행 확인 전). 테스트 WAR 성공은 실제 공지 앱 인수 검증과 구분한다.

**다음 작업** — test-v2 변경을 Poll SCM이 감지하는지 확인 후 Docker/ECR 연동. ECR 저장소 및 IAM 권한 인계 필요.

**증빙** — [Build #1 발췌](verification/smoke-test-build-1.log).

---

## 2026-11-25 (수) 22:30 · 저장소 문서 자동화 · 설계 결정 정리 (PR #7)

**확인한 결과**
- `topology.json` → 구성도 SVG·IP 표 자동 생성이 기존 그림과 같은 결과를 냄 (로컬 실행).
- AWS VPC를 `10.0.0.0/16`으로 바꾸면 “대역 겹침”으로 생성이 실패함 → 기본 VPC 대역 실수를 PR에서 잡을 수 있음.
- 문서 링크 검사: 깨진 링크 2건은 모두 이 PR(#3)의 파일을 가리킴 → #3 병합 후 해소.

**이번 PR(#3)에 반영**
- 체크리스트의 “Webhook 연결”을 Poll SCM 기준으로 수정, `deploy.env.example`에 `EKS_ASG` 추가.

**CI/CD 관련 설계 기록** — [ADR-0003 단일 EKS 블루그린](../docs/decisions/0003-blue-green-single-eks.md), [ADR-0004 Poll SCM](../docs/decisions/0004-jenkins-poll-scm.md), [배포 롤백 런북](../docs/runbooks/deploy-rollback.md) (초안 · 미검증)

**다음 작업** — 병합 순서 #3 → #7(Update branch) → #5. 11/26 인계 이슈 2건(이준호 앱, 이우빈 EC2·SG·IAM).

---

## 2026-11-25 (수) 21:40 · IP 대역표 반영

**확인한 결과**
- 팀 대시보드의 IP 대역·통신 허용표가 최신화됨 → 공용 문서 `docs/architecture/ip-plan.md`로 옮김 (PR #4, 제안 값).
- CI/CD에 걸리는 값: Jenkins는 퍼블릭 서브넷 `10.100.1.0/24`, Jenkins SG는 8080·22를 **실습 PC 공인 IP/32만** 허용, Ansible EC2와 EKS 워커는 프라이빗 앱 `10.100.11·12.0/24`, ALB → Pod 포트 8080, Jenkins·Ansible → EKS API·ECR 443은 IAM 역할 + Access Entry.

**바꾼 것**
- Jenkinsfile 트리거: SG 때문에 GitHub Webhook이 도달할 수 없어 `pollSCM('H/2 * * * *')`를 기본으로 추가 (`githubPush()`는 SG에 GitHub hooks 대역을 열 때를 위해 유지).
- Jenkins README·`deploy.env.example`에 서브넷 배치와 SG 조건 반영.

**막힌 부분 · 확인 필요**
- Webhook을 쓸지(SG에 GitHub hooks 대역 추가) Poll SCM으로 갈지 이우빈과 결정.
- 대시보드의 DVWA 포트(`:8081` vs `-p 8080:80`) 불일치 — 강민서·이준호 확인.

**다음 작업** — 11/26 이우빈에게 Jenkins EC2·SG·IAM 역할(ECR push, EKS Access Entry) 인계 요청

---

## 2026-11-25 (수) · 저장소 점검과 CICD1 준비

**확인한 결과**
- `cicd/` 하위 폴더 5개(jenkins·docker·kubernetes·ansible·verification)는 `.gitkeep`만 있었다. 구현 파일 0개.
- 진행률 집계(Actions, main `19674de`) 기준 CI/CD **0/8점**, 팀 전체 0/32점.
- CI/CD 파트 PR·작업 브랜치 없음. `evidence.json` 비어 있음.
- [app/README.md](../app/README.md) 인계표 6개 항목 모두 “확인 대기” → 빌드할 소스 위치, Java·Tomcat 버전, WAR 이름이 정해지지 않았다.
- `aws/`에 파일 없음 → Jenkins EC2 접속 경로와 Webhook 수신 경로 미전달.
- 저장소 쪽 준비 완료: README 라이브 패널, 이슈 폼, 진행률 자동 집계. 보안 자동 검사(gitleaks·PR 검사)는 PR #2.

**막힌 부분**
- 앱 소스 (이준호 → 강찬영). 없으면 `mvn package` 자체를 돌릴 수 없다.
- Jenkins EC2 (이우빈 → 강찬영). 없으면 Jenkins 설치·Webhook 연결을 시작할 수 없다.
- 둘 다 11/26 첫날 작업표의 인계 항목이다.

**이번에 만든 것 (미실행)**
- [jenkins/Jenkinsfile](jenkins/Jenkinsfile): Source → `mvn -B -ntp clean package` → JUnit 결과 → WAR·sha256 보관. 비밀값 없음, `APP_DIR`는 전역 환경 변수.
- [jenkins/README.md](jenkins/README.md): 설치·Job 설정·Credentials ID 규칙·성공 기준·문제 해결 순서.
- [config/deploy.env.example](config/deploy.env.example): 주소·계정 값은 예시만. 실제 값은 Jenkins 전역 변수.

**다음 작업**
1. 11/26 오전: 이준호에게 앱 인계표 6항목, 이우빈에게 EC2 접속 경로·IAM 역할·보안 그룹(8080은 관리자 IP + GitHub Webhook 대역만) 받기 — 인계 이슈로 요청
2. EC2에 Java 21·Maven·Jenkins 설치 → Pipeline Job(`cicd/jenkins/Jenkinsfile`) 수동 빌드 SUCCESS
3. Webhook 연결 → 테스트 커밋 push → 콘솔 SHA = GitHub SHA 확인
4. 콘솔 로그를 가려서 `verification/build-<번호>.log`로 저장 → `evidence.json`에 CICD1 등록 → CICD1 2/2점
5. 이어서 Dockerfile(CICD2)

**증빙** — PR #2 (보안 자동 검사), 이 작업일지 PR
