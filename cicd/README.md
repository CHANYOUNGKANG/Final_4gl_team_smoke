# CI/CD · 블루그린 배포

![강찬영 · CI/CD · 블루그린 배포](../docs/images/role-cicd.svg)

**담당자 메일**　[chanyoungcplus@gmail.com](mailto:chanyoungcplus@gmail.com)　·　[프로젝트 홈](../README.md)　·　[요구사항](../docs/requirements/README.md)

커밋 하나가 어떤 이미지로 배포됐는지 추적하고, 후보 기능 검사와 운영 전환·자동 복귀를 Jenkins로 연결한다.

| 작업 위치 | 올릴 내용 |
| --- | --- |
| [jenkins/](jenkins/) | Jenkins 파이프라인 설정·빌드 기록 |
| [docker/](docker/) | WAR 실행 이미지의 Dockerfile·빌드 컨텍스트 |
| [kubernetes/](kubernetes/) | Blue·Green Deployment, Service, readiness probe |
| [ansible/](ansible/) | 후보 배포·검증 및 트래픽 전환 호출 플레이북 |
| [verification/](verification/) | 빌드·배포 로그, 전환 전 차단·자동 롤백 측정 결과 |
| [evidence/](evidence/) | 가린 캡처와 “무엇을 증명하는지” 색인 |
| [config/](config/) | 환경 값 예시(`*.example`) — 실제 값은 Jenkins 전역 변수 |

**작업일지** [WORKLOG.md](WORKLOG.md) · **Jenkins 설정** [jenkins/README.md](jenkins/README.md)

## 최신 현황 (2026-12-02 오후)

[최종 성능·장애 대응](verification/1202-performance-final.md) · [발표 제작 가이드](../docs/presentation/cicd-day5-storyboard.md). Blue 72c29ee 운영, DB_POOL_MAX=4 양쪽 설정, Blue Redis 활성화, CPU Limit 500m 유지. PR63 병합/CI50 25/25. 1,000 VU 503 4,618→0, P95 1,550→200.73ms, 1,500 VU PASS, 2,000 VU 자동 중단. 추가 부하 시험 종료. 설정 정합성 사전 검사 미구현.

![최종 성능](evidence/1202-performance-final.svg)

[실제 마스킹 캡처 32장 및 발표 후보](evidence/1202-afternoon-screenshot-index.md).

## 오전 현황 (2026-12-02, 당시 기록)

[DAY5 상세 검증](verification/1202-final-release.md) · [작업일지](WORKLOG.md). 실제 신규 이미지 배포 SUCCESS, Green 9409522 운영, 전환 23.55초, 통합 롤백 25.09초, 3개 시험 HTTPS 698/698 성공. Descheduler 자동 중지/복원 및 양 슬롯 Slack Secret 참조 유지. 운영 Redis 10/10 HTTP200, MISS1/HIT9. 아래 11/30 내용은 과거 기록이며 최종 상태는 위 오후 문서를 우선한다.

- [k6 부하 시험](verification/1202-k6-loadtest.md): 10/30/100/300 VU 각 60초, 26,005 요청·25 실패·99.90% 성공. 300 VU 289.04 RPS, P95 89.94ms, Redis HIT 99.80%, threshold PASS. 최대 처리량/CPU 및 실패 원인 미확인. 기존 무중단 표본과 별도.

## 과거 현황 (2026-11-30 오전)

[DAY3 일지](../docs/daily/1130.md) · [실제 CI #18](verification/1130-notice-ci-build-18-auto.log) · [실제 Green 검증·AWS 인계](verification/1130-green-functional-check.md)

| 범위 | 상태 | 증빙 |
| --- | --- | --- |
| CI 및 ECR | 실제 JSP 1.1.0 main SCM 자동 CI #18 및 ECR 성공 | [CI #6](verification/1127-notice-ci-build-6-auto.log) · [PR #21 시험](verification/1127-pr21-final-compatibility.log) |
| 정적 CD | EKS 후보 Green 갱신 성공 | [CD #4](verification/1127-notice-cd-build-4-deploy.log) |
| 정적 Blue/Green | 전환 20.23초, 복귀 21.56초, 연속 HTTP 341/341 성공 | [Release #5](verification/1127-notice-release-build-5-rollback.log) · [측정](verification/1127-alb-continuity-summary.md) |
| 동적 Plan | 활성 슬롯 자동 판별, 상위 CI에서 호출 성공 | [Handoff #2](verification/1127-notice-handoff-build-2.log) · [Plan #3](verification/1127-notice-plan-build-3-upstream.log) |
| 실제 JSP 앱 | PR #21 병합, 기존 H2/CRUD checker 성공 | [앱](../app/README.md) · [기존 레퍼런스](../app-reference/README.md) |
| 실제 운영 통합 | 실제 Green RDS/EFS/CRUD 및 TG 검증 성공 기록, 업무 전환 및 동적 CD/Release 대기 | [운영 준비](kubernetes/NOTICE-PROD.md) |

## 운영 안전선 및 남은 일

- 기존 `smoke-notice-cd` / `smoke-notice-release`는 정적 앱 실험 전용이며 수동 실행, 기존 성공 상태에서 반복 실행 금지.
- 기존 `smoke-notice-ci`의 Dockerfile 및 자동 호출 설정은 그대로 유지. main Poll SCM에 따른 빌드/ECR 등록은 기존 설정대로 발생할 수 있으나 배포·ALB 변경은 없음.
- UID/GID 1500:1500 정식 Dockerfile은 PR #22 병합 및 CI #18 검증 완료.
- [동적 Plan](jenkins/Jenkinsfile.notice-plan)은 읽기 전용, [렌더러](kubernetes/render-notice-prod.py)는 로컬 전용. 후보 배포 및 운영 트래픽 변경 권한을 부여하지 않는다.
- RDS boarddb 및 EFS RWX 실제 Green 연동 검증 확인. 신규 첨부, 실제 양쪽 버전, 동적 배포/전환/롤백 검증 대기. Slack #34 병합 완료; 실제 배포 알림 수신 검증만 남음.
- [작업일지](WORKLOG.md) · [이미지 색인](evidence/2026-11-27/README.md) · [요구사항](../docs/requirements/README.md) · [시연 기록표](../docs/delivery/README.md). PNG와 원본 CSV는 미등록. 실측 성공과 운영 완료 판정은 구분한다.

[PR #18](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/18) · [PR #19](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/19) · [PR #20](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/20) · [PR #21](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/21)

## DAY3 실제 업무 전환 (12:30)

[실제 첨부·최초 Green 전환·Blue 배포/AZ 분산](verification/1130-jsp-attachment-and-first-switch.md) · [신규 JSP release 잡 안내](jenkins/NOTICE-JSP-RELEASE.md). 기존 정적 CD/Release 실행 금지. 실제 Green100, Blue 후보 준비. 실제 자동 롤백/연속 요청·Slack 수신은 신규 잡에서 검증. 전체 CI 자동 연쇄는 첫 시험 후 승인 시에만 활성화.

## DAY3 12:43 실측 완료

[실제 JSP Jenkins 결과](verification/1130-jsp-live-rollback.md): 12:43 실제 JSP Jenkins ROLLBACK_TEST SUCCESS: Green→Blue 21.69초, 합성 실패→Green 자동 복귀 23.93초, HTTP 262/262(실패0), CSV·로그 아카이브, Slack 발송 성공. CICD4 실행 근거 등록. 전체 Git→CI→DEPLOY_SWITCH 자동 호출 및 신규 후보 배포 실측은 별도; 워커 장애·HTTPS·테스트 데이터 정리 미확인.

## 11/30 12:58 전체 자동 연쇄 성공

[실측 근거](verification/1130-full-cicd-auto-release.md): 12:58 실제 자동 연쇄 SUCCESS: SCM→CI #25→JSP release, Blue 신규 1bf8322 patch·Ready2/Healthy2·기능 PASS, Green→Blue 전환 21.97초, HTTP 148/148·실패0, CSV/로그 아카이브, Slack 발송 성공. 하위 잡 약 6분57초(상위 CI 제외). 이전 합성 롤백 262/262와 별도 실측. 상위 #25 콘솔/해시 세부 및 워커 장애·HTTPS·시험 데이터 정리 별도.
