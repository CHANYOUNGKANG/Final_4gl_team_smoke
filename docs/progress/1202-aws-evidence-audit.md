# 2026-12-02 DAY5 — AWS HTTPS 전환·복귀 실행 근거 감사

[기존 산정 규칙](README.md) · [근거 등록](evidence.json) · [DAY4 판정](1201-aws-evidence-audit.md) · [요구사항](../requirements/README.md)

## 기준과 변경 범위

최초 감사 기준 main `50e81f273b77a54c22734a51afaab06d6549edaf`에서 계산·등록 근거 대상 **165개 파일**의 Git blob SHA를 대조한 후 원래 `tools/progress/report.py`를 실행했다. 계산 코드 SHA는 `3175511bd4d639e8e24322d288e63677594a1595`로 그대로다. 등록 전 결과는 **AWS 7/8(87.5%), 팀 23/32(71.9%)**이며 공식 Issue #1의 당시 값과 일치한다.

이후 main `0f961a3a4f609daa9680077c9a7d19b05d809596`와 PR #67을 추가 대조했다. 진행률 코드·등록 근거 JSON은 동일하고 서버 README·WORKLOG·검증 문서와 발표 후보가 보완됐다. 새 서버 자료까지 추가해 재계산했다. 당시 상세 보완 초안을 적용한 원래 계산기 결과는 **AWS 8/8(100%), 팀 24/32(75.0%)**였으며 다른 파트 점수는 동일했다.

그 뒤 예약 자동화의 [PR #68](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/68)이 **17:27:33 KST**에 병합됐고, 기준 main은 `c1b52819aa0a25d1bb7ca0268af3e1d2694ccf2e`로 바뀌었다. 이 main에는 AWS2 실행 검증이 **이미 등록**돼 있다. PR #68의 원문과 근거를 적용해 원래 계산기로 재계산한 결과도 **AWS 8/8(100%), 팀 24/32(75.0%)**다. 이번 후속 게시의 역할은 자동화 기록을 보존하면서 상세 명령·출처·실제 캡처와 추가 지표를 보완하는 것이며, 같은 공동 시험을 다시 가산하지 않는다.

이번 판정은 DAY4에 남아 있던 **현재 ALB HTTPS 443 경로의 실제 전환·이전 버전 복귀**에 새로운 실행 근거가 있는지 확인한다. 진행률 코드·인수 기준·타인 근거를 변경하지 않는다. 구현 신호만 있거나 사용자 요청·예정만 있는 작업에 검증 점수를 주지 않는다.

## 이정표별 판단

| 이정표 | DAY4 | DAY5 판단 | 근거와 범위 |
| --- | ---: | ---: | --- |
| AWS1 두 AZ EKS 기반 | 2 | 2 유지 | 기존 실제 구성·검증 유지. 당일 정상 관측을 새 이정표로 중복 가산하지 않음 |
| AWS2 ALB HTTPS와 전환·복귀 | 1 | **2 유지** | PR #68에서 이미 등록된 당일 실제 HTTPS 443 전환·자동 복귀, 버전별 응답과 연속 요청 CSV를 보완 설명. 상세는 아래 대조표 |
| AWS3 게시글·첨부 이관 | 2 | 2 유지 | 기존 건수·digest·첨부 SHA 대조 유지. 당일 부하시험을 새 이관으로 계산하지 않음 |
| AWS4 워커 교체·장애 관찰 | 2 | 2 유지 | DAY4의 통제된 교체와 실제 요청 표본을 유지. DAY5 CPU·CloudWatch 자료는 추가 관찰이지 중복 점수가 아님 |
| **AWS 합계** | **7/8(87.5%)** | **8/8(100%)** | 대표 4개 구축 이정표의 판단. 전체 요구사항·운영 준비·모든 장애 시나리오 완료를 뜻하지 않음 |

PR #68의 AWS2 실행 근거 등록으로 기존 계산 방식의 팀 합계는 **24/32(75.0%)**이며 이번 후속 상세 보완에서도 그대로다. 공식 집계의 최신 반영 상태는 [Issue #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)과 [진행률 Actions](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/actions/workflows/project-progress.yml)에서 확인한다. 이 문서의 판정표를 원격 게시 완료의 증거로 사용하지 않는다.

## AWS2 — 이미 main에 있는 실제 공동 실행 결과

[SRS-REQ-02](../requirements/README.md)는 이우빈을 주 담당, 이준호·강찬영을 협업 담당으로 두고 HTTPS ALB와 전환·복귀, 버전별 응답 확인을 요구한다. AWS 구성·권한 인계와 CI/CD 담당의 실제 ALB 전환 검증을 공동 실행 근거로 연결한다. **Jenkins·배포 스크립트 전체를 이우빈 개인 구현 실적으로 기록하지 않는다.**

[PR #59](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/59)(10:47:32 KST 병합)의 Descheduler guard와 [PR #61](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/61)(11:18:06 KST 병합)의 실행 기록을 읽었다. 당시 PR 본문에 남은 이전 상태 문구보다 실제 병합 메타데이터와 최신 main의 실행 자료를 우선한다.

| 시험 — 모두 12/2 KST | 실제 확인 결과 | 원본에 연결한 기록 |
| --- | --- | --- |
| 09:50~09:52 HTTPS ROLLBACK_TEST | Blue `1bf8322` → Green `c47bb89`, 전환 확인 22.52초, 합성 검사 실패 뒤 Blue 복귀 확인 25.02초, **270/270 HTTP200·PASS** | [실제 발췌 로그](../../cicd/verification/1202-https-rollback-excerpt.log) · [270행 CSV](../../cicd/verification/1202-https-rollback-continuity.csv) |
| 10:22~10:24 Descheduler 통합 ROLLBACK_TEST | suspend → idle 확인 → 실제 전환 23.38초 → 합성 검사 실패 → Blue 복귀 25.09초 → 원래 suspend=false 복원, **274/274 HTTP200·PASS** | [통합 발췌 로그](../../cicd/verification/1202-guard-rollback-excerpt.log) · [274행 CSV](../../cicd/verification/1202-guard-rollback-continuity.csv) |
| 10:48~10:56 신규 DEPLOY_SWITCH | Green `9409522` 후보 Ready2/Healthy2·기능 확인 후 실제 전환 23.55초, **154/154 HTTP200·PASS**, Descheduler 원상복원 | [배포 발췌 로그](../../cicd/verification/1202-deploy-excerpt.log) · [154행 CSV](../../cicd/verification/1202-deploy-continuity.csv) |

전체 실행 순서·HTTPS 대상·실행 주체·제한은 [CI/CD DAY5 실제 배포 기록](../../cicd/verification/1202-final-release.md)을 따른다. 12/1의 TLS 접속과 VERIFY는 구현 확인이었지만, 위 12/2 기록에는 **현재 443 라우팅 변경과 이전 버전 응답 복귀가 실제로 포함**되어 DAY4의 미확인 항목을 해소한다.

### CSV 독립 재집계

원격 CSV의 실제 각 행을 읽어 확인했다. 새 성공 행이나 로그를 생성하지 않았으며 기존 CI/CD 파일은 복제·수정하지 않는다.

| CSV | 총 행 | `/health` | `/notices` | HTTP200 | PASS | `/health`에서 확인한 버전 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| HTTPS rollback | 270 | 135 | 135 | 270 | 270 | Blue `1bf8322` 68회, Green `c47bb89` 67회 |
| Descheduler 통합 rollback | 274 | 137 | 137 | 274 | 274 | Blue `1bf8322` 71회, Green `c47bb89` 66회 |
| 신규 deploy | 154 | 77 | 77 | 154 | 154 | Blue `1bf8322` 39회, Green `9409522` 38회 |
| 합계 | **698** | **349** | **349** | **698** | **698** | 세 시험의 합계이며 하나의 연속 시험은 아님 |

두 롤백 CSV에는 BASELINE·SWITCH·CANDIDATE·ROLLBACK·RESTORED 단계가 있으며, 배포 CSV는 BASELINE·SWITCH·CANDIDATE 단계다. 마지막 RESTORED 단계와 원래 Blue 버전 응답을 함께 확인했다.

발췌 로그의 앞부분에는 단위 테스트가 출력한 `elapsed_s=0.00`과 모의 suspend/restore가 포함돼 있다. 실제 시험 시간은 그 뒤의 ACTIVE·SLOT·SWITCH REQUEST·검증 결과로 구분했다. 합성 실패를 주입했지만 실제 ALB 라우팅의 복귀를 검증한 것이며, 앱의 자연 장애나 실제 워커 장애 시험으로 부르지 않는다.

신규 배포의 154행은 후보 준비 후 전환 구간이다. 후보 patch부터 Healthy까지 약 6분06초가 걸린 전체 준비 구간을 154건으로 모두 관찰했다고 쓰지 않는다. 오후 Blue `72c29ee` 개선 버전의 별도 배포에 오전 전환 시간 23.55초를 재사용하지 않는다.

## DAY5 성능·CPU·비용 자료의 해석

오늘 [최종 성능 기록](../../cicd/verification/1202-performance-final.md)과 [32장 실제 캡처 색인](../../cicd/evidence/1202-afternoon-screenshot-index.md)은 별도 공동 작업이다. 강찬영은 부하시험·배포·분석, 이준호는 앱의 Redis/HikariCP 개선, 이우빈은 AWS 지표·DB 연결 한도·CPU 통계를 담당한 것으로 구분한다.

- 1,000 VU 개선 전후와 1,500·2,000 VU의 서로 다른 요청 수·실패·시험 시간을 구분한다. 2,000 VU는 약 12초 자동 중단이며 status0은 HTTP 응답 미수신이다. 1,500 VU 통과를 장시간 운영 최대 수용량으로 확정하지 않는다.
- CloudWatch 지표는 메트릭·통계·1분/5분 집계·표시 구간을 보존한다. 그래프 근사값이나 팀원 전달값을 원시 CLI 수치·단일 원인 증명으로 바꾸지 않는다.
- cgroup CPU 누적값이나 333초 구간 차분은 해당 60초 k6 시험만의 값이 아니다. throttled 기간 비율이나 누적 throttled 시간을 HTTP 응답 지연·장애 시간으로 해석하지 않는다.
- 문의 Slack Secret·배포 인계는 [Issue #56](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/56), 기존 권한·설정 인계는 [Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11), 알림 설계·기준 합의는 [Issue #45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45)에 이어 기록한다. 최신 [PR #67](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/67)(17:05:37 KST 병합)의 [서버 운영 확인 §4](../../server/verification/1202-ops-check.md#4-aws-홈페이지-문의--슬랙-운영-확인)에서 이준호가 운영 사이트 문의 접수와 11:21 KST `[문의 #13]` Slack 실제 수신을 확인했다. Secret 주입·배포는 강찬영·이우빈의 공동 인계이며, 문서에 연결된 기존 서버 마스킹 캡처 두 장을 재사용한다. 다른 요청·체크리스트까지 자동 완료로 확대하지 않는다.

### 예약 자동화의 405행과 상세 CSV 461행의 관계

[PR #68의 CloudWatch 발췌](../../aws/verification/1202-cloudwatch-metrics.log)는 RDS 175행·ElastiCache 175행·ALB 55행, 총 **405행**이다. [상세 CSV](../../aws/verification/1202-cloudwatch-observed.csv)의 해당 405행을 지표·UTC 시각·통계 수치·단위별로 대조했으며 **누락·상이 0개**다. 기존 자동화 파일을 삭제하거나 대체하지 않는다.

CSV의 추가 **56행**은 같은 첨부에서 확인한 EC2 두 워커의 `CPUUtilization`, `CPUCreditBalance`, `CPUCreditUsage`, `CPUSurplusCreditBalance` 각 14행이다. 워커별 4지표 × 7개 5분 시점(02:30~03:00 UTC)이므로 2 × 4 × 7 = 56행이다. 새 시험 56건이나 지표 결과 증가가 아니라 **동일 원문에서 추출한 범위의 차이**다. 전체 조회 범위 02:30~03:05 UTC, EC2 300초·나머지 60초, 치환한 dimensions와 원문 줄 번호는 상세 CSV 및 [마스킹 원문](../../aws/verification/1202-cloudwatch-cli-observed.log)에서 확인한다. 반환되지 않은 데이터는 0으로 채우지 않았다.

## 점수와 별개로 남는 검증

현재 4개 구축 이정표의 8/8 판단과 별개로, 최소권한·개인 임시 IAM 회수, 배포 설정 영속화 및 누락 차단, guard 강제 종료/복원 실패 실환경 검증, 비용 스케줄 자동 실행·나머지 예산 알림 조건·지원 요금 처리 등은 각각 실제 근거가 필요하다. [비용·예산 확인 기록](../../aws/operations/1202-cost-monitoring.md)의 Lambda 수동 비용 보고와 **12:14 KST Budgets ACTUAL 80% Slack 수신은 실제 화면에서 확인**됐으며, 4시간 Scheduler 설정 활성만으로 예약 실행 성공을 확정하지 않는다. 새 부하 시험·인프라 변경은 이번 게시 작업에 포함하지 않는다.

특히 [NFR-05](../requirements/README.md)는 **첨부 다운로드 부하 중 공지 응답과 캐시를 거치지 않는 경로**를 요구한다. 캐시 활성화된 `/notices` GET의 단기 k6 결과만으로 NFR-05 전체를 완료 처리하지 않는다. 3인 체제에 따른 공용 범위·타인 이정표 변경도 이번 AWS 근거 보완에서 임의 수행하지 않는다.
