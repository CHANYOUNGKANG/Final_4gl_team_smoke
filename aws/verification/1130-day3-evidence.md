# 2026-11-30 DAY 3 — AWS 실제 자료와 출처

[AWS 현황](../README.md) · [작업일지](../WORKLOG.md) · [인프라·접근](../infrastructure/1130-cloudfront-and-access.md) · [동기화·복원](../migration/1130-sync-cloudfront-recovery.md) · [모니터링·비용](../operations/1130-monitoring-and-budget.md)

## 수집 범위와 판정 방법

작업일은 2026-11-30(월), Asia/Seoul이다. 사용자 요청의 “3일차”와 프로젝트 당일 대화를 기준으로 하며, 요청 양식에 남아 있던 11/26을 새 작업일로 사용하지 않았다.

17:20 예약 작업의 [PR #48](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/48)은 **17:28 KST에 main으로 병합**됐다. 그 작업에서 AWS 진행률은 **6/8점(75%)**으로 반영됐다. 이번 후속 작업은 이미 게시된 DAY3 기록에 실제 캡처 9장과 명령·출처·검증 한계를 보완하는 것이다. 같은 실적을 새로 수행하거나 진행률을 다시 가산한 것으로 기록하지 않는다.

프로젝트 “파이널 프로젝트”의 당일 전체 작업을 먼저 검색하고, 「20261130 3일차」·「CloudWatch 경보 테스트」·「IAM 사용자 생성 요청」의 후속 결과를 주제별로 검색했다. 대화 생성일이 아닌 메시지의 한국 날짜를 기준으로 했다. 검색 기준 구간은 00:00–17:20 KST이며 일부 응답이 발췌·절단되어 전체 대화를 모두 열람했다고 보장하지 않는다. 검색으로 회수되지 않은 작업을 실패·미수행으로 단정하지 않았다.

접근 가능한 당일 첨부 136개(PNG 134개, 발표 참고 md/zip 각 1개)를 수집했다. PNG는 SHA-256 기준 131종이며, 이번에 새로 게시할 대표 캡처는 9장이다. Redis 구성 화면과 Slack 수신 화면은 이미 게시된 팀 캡처를 재사용한다. 원본의 주요 결과를 직접 열어 읽고, OCR는 후보 탐색과 공개본 검사에 보조적으로 사용했다. 최신 첨부 업로드 시각은 17:14:45 KST다. **첨부 업로드 시각, 화면 안 실행 시각, 대화 메시지 시각을 서로 대신 쓰지 않는다.**

이 문서의 관찰은 사용자가 당일 실행해 공유한 원본과 팀 GitHub 기록을 확인한 것이다. 이번 문서화 세션에서 AWS·EC2·Kubernetes 명령을 새로 실행하지 않았다. PC/EC2에만 있는 파일, Terraform 전체 원문, CronJob YAML 전체, dashboard.json, CloudShell의 before.json/update.json을 확보했다고 주장하지 않는다.

| 근거 종류 | 사용하는 범위 |
| --- | --- |
| 실제 첨부 원본 | 화면에 보이는 저장된 설정, 명령과 출력. 아래 공개 사본과 상세 문서의 전사 발췌로 연결 |
| 사용자 메시지 검색 회수 | 메시지 시각과 실제 보고·명령의 회수 범위. 첨부 출력과 대조하며 원문 전체라고 부르지 않음 |
| 팀원 전달·팀 GitHub 기록 | CI/CD 구축, Redis 앱 시험, Slack 수신 등 협업 주체를 표시해 원래 문서로 연결 |
| 제안·계획·미확인 | 실행 자료와 분리. 어시스턴트의 이전 성공 요약이나 예상 진행률을 완료 근거로 사용하지 않음 |

## 회수된 주요 대화 메시지

아래는 검색 결과에서 사용자 메시지로 구분된 항목이다. 조회 결과의 임시 식별자를 영구 대화 ID로 사용하지 않는다.

| 대화 검색 범위 | 메시지 시각 KST | 회수된 내용과 구분 |
| --- | --- | --- |
| 20261130 3일차 | 11:39:00 | CI/CD 팀원 전달: 실제 Green 전환·첨부 교차 Pod 시험, Blue 교체의 ECR DescribeImages 권한 부족. 후속 성공은 팀 문서와 함께 확인 |
| 20261130 3일차 | 11:45:51 | ASG Min/Desired 2, Max 3, 인스턴스 두 대 Healthy/InService. 상태 조회이며 장애 시험은 아님 |
| CloudWatch 경보 테스트 | 14:31:29 | 실제 경보 7개 이름 확인. 다른 경보 이름을 사용한 set-alarm-state는 ResourceNotFound |
| CloudWatch 경보 테스트 | 14:32:57 | 7개 OK·ActionsEnabled=true, AlarmActions/OKActions 빈 배열, 당시 SNS 목록 없음. 이후 SNS 연결 결과로 상태 갱신 |
| CloudWatch 경보 테스트 | 14:59:02 | 팀원이 SNS smoke-alerts·Amazon Q→Slack 테스트 수신을 인계하고 7개 경보 액션 연결·시험 요청 |
| 20261130 3일차 | 15:23:53 | 팀원 전달: Redis OSS 7.1 TLS/AUTH·PING/SET/GET/TTL/DEL 확인 및 시험 Pod 정리. AWS 개인의 앱 구현 실적으로 바꾸지 않음 |
| 20261130 3일차 | 16:52:16 | 발표에 필요한 핵심 검증 위주로 캡처 수를 조절해 달라는 사용자 요청 |
| 20261130 3일차 | 17:04:13 | Redis OSS 7.1.0·단일 노드·TLS Required·저장 암호화 확인. 실제 첨부 상세 화면과 일치 |

## 이번에 추가하는 실제 공개 캡처 9장

원본의 관리 IP·계정·ARN·리소스 식별자·엔드포인트를 불투명하게 제거했다. 공개본을 다시 열어 확인했고 PNG 메타데이터를 제거했으며 마스크 바깥 픽셀이 원본과 같은지 대조했다. 생성 이미지나 GitHub 자동화 예시 화면을 구축 증거로 쓰지 않았다. 아래 표의 시각은 전부 **업로드 시각 KST**다.

| 번호 | 공개 파일·상대경로 | 원본 파일명 | 업로드 시각 KST — 모두 11/30 | 증명하는 내용 | 증명 범위의 한계 |
| --- | --- | --- | --- | --- | --- |
| 1 | [1130-cloudwatch-seven-alarms-masked.png](../evidence/1130-cloudwatch-seven-alarms-masked.png) | `image(20261130-081447).png` | 17:14:45 | `describe-alarms`에서 경보 7개 모두 `OK` | 당시 상태 조회. 실제 장애 발생·임계값 초과·Slack 수신 성공을 단독으로 증명하지 않음 |
| 2 | [1130-asg-two-healthy-instances-masked.png](../evidence/1130-asg-two-healthy-instances-masked.png) | `image(20261130-081433).png` | 17:14:32 | ASG min 2·max 3·desired 2, 인스턴스 2개 `InService`·`Healthy` | 기존 정상 상태. 워커 중단 후 ASG 대체·Ready 시간 시험이 아님 |
| 3 | [1130-cloudwatch-dashboard-masked.png](../evidence/1130-cloudwatch-dashboard-masked.png) | `image(20261130-032102).png` | 12:21:01 | 실제 CloudWatch 대시보드 11개 위젯, 경보 7개 정상과 ALB·ASG·워커 CPU·RDS 지표 | HTTP 5xx 위젯은 당시 데이터 없음. 전체 dashboard.json 원문이나 장애 복구 실측을 뜻하지 않음 |
| 4 | [1130-cloudfront-s3-access-and-hash-masked.png](../evidence/1130-cloudfront-s3-access-and-hash-masked.png) | `image(20261130-020139).png` | 11:01:38 | S3 정책의 CloudFront 서비스·SourceArn 조건, S3 직접 HTTP 403, CloudFront HTTP 200·189,525bytes·첨부 해시 | 조회된 정책과 실제 객체 시험 범위. 전체 배포 설정 원문이나 ALB 도메인·ACM·HTTPS 완료의 증거는 아님 |
| 5 | [1130-s3-scheduled-sync-masked.png](../evidence/1130-s3-scheduled-sync-masked.png) | `image(20261130-013230).png` | 10:32:29 | 두 번째 신규 파일 동기화 관찰 24초·다운로드 SHA, Job 두 개 Complete, 시험 후 `suspend=True` | 파일 반영 대기 시간과 Job 실행 시간을 구분. 상시 예약 운영 상태가 아님 |
| 6 | [1130-budget-alert-thresholds-masked.png](../evidence/1130-budget-alert-thresholds-masked.png) | `image(20261130-071312).png` | 16:13:11 | 저장된 예산 알림 3개: 실제 비용 80%·100%, 예상 비용 100%; 기준 US$20 | 화면상 임계값 미초과. 비용 알림 실제 수신이나 최종 청구액은 별도 확인 |
| 7 | [1130-cost-explorer-usage-masked.png](../evidence/1130-cost-explorer-usage-masked.png) | `image(20261130-073328).png` | 16:33:28 | 11/25~11/30 Cost Explorer 총 US$34.15, 일평균 US$5.69, 서비스 16 | 해당 보고 기간·필터의 관측치. 11/30 US$0.00을 무료 운영·최종 비용 0으로 해석하지 않음 |
| 8 | [1130-rds-restore-duration-masked.png](../evidence/1130-rds-restore-duration-masked.png) | `image(20261130-043926).png` | 13:39:25 | `wait db-instance-available` 성공과 복원 관찰 12분 35초, 화면 내부 UTC 시각 | 타이머·creating 관찰부터 PITR 시험 DB Available까지. API 요청 제출 시각·데이터 검증 완료·업무 앱 전체 RTO와 구분 |
| 9 | [1130-s3-version-recovery-masked.png](../evidence/1130-s3-version-recovery-masked.png) | `image(20261130-045728).png` | 13:57:27 | 원본·복원 SHA 일치, `cmp` 성공, `S3 RECOVERY PASS` | 별도 시험 객체의 버전 복원. 실제 업무 첨부를 손상시킨 장애 복구 사건이나 복구 시간 측정이 아님 |

### 기존 팀 캡처 재사용

| 기존 공개 캡처 | 이번 기록에서 사용하는 범위 | 구분 |
| --- | --- | --- |
| [Redis 단일 노드·암호화 구성](../../cicd/evidence/2026-11-30/redis/1130-01-elasticache-masked.png) | Redis OSS 7.1.0, 단일 노드 Available, 전송·저장 암호화 | AWS 원본 `image(20261130-080357).png`에서도 같은 구성 범위를 확인했다. 새 AWS 이미지로 중복 게시하지 않으며, TLS/AUTH·앱 표본은 [팀 실행 기록](../../cicd/verification/1130-redis-live-candidate.md)으로 별도 연결 |
| [CloudWatch ALARM·OK Slack 수신](../../server/evidence/2026-11-30/1130-08-slack-cloudwatch-alarm-ok-masked.png) | 강제 상태 시험의 ALARM·OK 메시지가 채널에 도착한 실제 화면 | 서버 담당자의 협업 증빙을 재사용. 실제 워커 장애나 비용 알림 수신 시험과는 다름 |

## 공개하지 않은 원본에서 확인한 보조 결과

대표 이미지만 게시하되 다음 원본의 실제 명령·출력은 상세 문서에 발췌했다. 파일명 자체로 실행 시각을 추정하지 않는다.

| 원본 파일 식별자 — 모두 image(20261130-HHMMSS).png | 실제로 읽은 범위 |
| --- | --- |
| 003708, 004350, 004415, 004912, 004924, 011536, 011710 | 두 AZ 노드, Green health/version 200, DB/storage UP, EFS 마운트·UID/GID1500, 잘못 입력한 ID의 404 후 실제 ID로 189525bytes 첨부 다운로드·SHA 일치 |
| 012230, 012252, 012811, 012827, 013213 | CronJob 실제 describe 설정, 첫 신규 파일 32bytes·두 Pod 해시, 예약 Job 15초/13초, 두 번째 지연 시험의 시작 시각·원본 해시 |
| 020155, 020432 | CloudFront 3회 HTTP200, Miss→Hit→Hit 및 age2/4, Deployed·Enabled·redirect-to-https, S3 PAB 네 항목 true |
| 022211, 022456, 022524, 023359, 023818, 024517, 024810, 030456, 030621 | 경보 생성 전·후 설정 구분, 실제 경보 생성 명령, ASG_NAME 빈 값 오류, ASG 지표 수집 설정, RDS 기존 설정 및 경보 후속 상태 |
| 033217, 033850, 034355, 044351, 044631, 044645, 045217, 045258, 050228 | RDS PITR 입력·creating·타이머, ERROR1045 후 master TLS 접속, 복원 DB 15/2/6·digest, 시험 DB 삭제 후 원본만 available |
| 045702, 045717, 050207 | S3 별도 시험 객체 버전·delete marker 생성과 제거, 시험 버전 정리 후 Versions/DeleteMarkers 없음 |
| 060545, 060608, 060629, 060647, 060656 | SNS 기존 속성, 경보 7개 업데이트 완료 메시지, 화면에 보이는 4개 최종 액션 조회, ALARM→OK 상태 이력과 SNS 액션 성공 2건 |
| 061817, 063020, 063040, 063047, 063355 | 시험 Pod 전용 임시 RBAC 생성·삭제, Redis Secret 존재/키 구성 여부, Pod ENI의 SG 연결, Ansible 역할의 최종 can-i 네 항목 no |
| 071224, 071759, 072321 | 저장된 월 US$20 예산, SNS 구독 확인, Billing 표시값. 비용 알림 Slack 수신이나 최종 청구액은 별도 |
| 080357, 080513, 080731, 080938, 081010, 081226, 081410 | Redis 실제 구성·연결 설정, Terraform/Jenkins 저장된 관리 /32 규칙, 기존 SSH 세션 변수, Terraform AdministratorAccess·Boundary null, 최신 노드·Deployment·Pod와 PDB 조회 결과 |

## 같은 숫자를 다른 시험에 섞지 않기

| 구분 | 확인 결과 | 해석 |
| --- | --- | --- |
| 11/27 수동 동기화 | 수동 Job 24초 | DAY2 이력 |
| 11/30 첫 예약 동기화 | 두 Job 15초·13초, 시험 파일 32bytes, SHA 22ed352e9bede6de3774ac428bbe6052d5427f38672f187bac0c26c3e64ef195 | 신규 파일 예약 실행 확인 |
| 11/30 두 번째 동기화 지연 관측 | 24초, SHA f4effa4fb884b539f8d07c3713f2c1383ee5a121d9c78474949224e659d7b49d, 두 Job 각각14초 | 첫 시험과 다른 파일. Job 실행 시간과 파일 반영 대기 시간도 다름 |
| 11/27 RDS 이관 기준 | 공지14·첨부1·문의6 및 원본 digest 일치 | 기존 AWS3 검증 유지 |
| 11/30 복원 DB 조회 | 공지15·첨부2·문의6 | 복원 시점 데이터. 오늘 운영 원본 전체와 동시 대조한 출력은 미확보 |
| 11/30 PITR Available 관측 | 12:42:28→12:55:03 KST, 12분35초 | 타이머와 creating 관찰부터 Available까지. API 제출 시각·앱 RTO와 다름 |
| 11/30 CloudWatch 강제 상태 시험 | 15:04:32.417 ALARM→15:04:47.056 OK | 알림 전달 경로 검증. 실제 워커 장애·지표 임계값 초과 실험과 다름 |

## 팀 근거 재사용

- [실제 Green 기능·AWS 인계](../../cicd/verification/1130-green-functional-check.md)
- [신규 첨부·최초 전환·Blue 배치](../../cicd/verification/1130-jsp-attachment-and-first-switch.md)
- [JSP 자동 롤백 262/262](../../cicd/verification/1130-jsp-live-rollback.md)
- [전체 자동 연쇄 148/148](../../cicd/verification/1130-full-cicd-auto-release.md)
- [Redis 실제 구성·TLS/AUTH·후보 캐시·격리 FALLBACK](../../cicd/verification/1130-redis-live-candidate.md)
- [이미 게시된 Redis 실제 구성 캡처](../../cicd/evidence/2026-11-30/redis/1130-01-elasticache-masked.png)
- [AWS 경보 Slack 수신 — 서버 협업 기록](../../server/verification/1130-slack-alert-check.md)
- [이미 게시된 Slack 실제 수신 캡처](../../server/evidence/2026-11-30/1130-08-slack-cloudwatch-alarm-ok-masked.png)

팀원의 코드·로그·이미지를 AWS 폴더에 중복 복제하지 않았다. 실제 앱 전환·자동 복귀와 SNS/Slack 수신은 협업 결과로 연결하며 AWS 개인의 단독 구축 실적으로 쓰지 않는다.

## 남은 근거

ALB 도메인·ACM·TLS 접속, 워커 중단 중 요청 결과와 대체 노드 Ready 시간, 비용 알림 실제 수신, 같은 기준의 비용 집계 대조, 관리 SG 변경 후 새 접속, Terraform 권한 축소 결과, 최종 FILE_BASE_URL·CronJob 운영 정책은 별도 후속 확인이 필요하다. 미확인 자료를 이미 검증된 기존 기록에서 삭제하거나 사용자에게 모든 자료를 다시 보내 달라고 요구하지 않는다.
