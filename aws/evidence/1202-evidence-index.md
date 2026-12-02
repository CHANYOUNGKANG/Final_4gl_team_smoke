# 2026-12-02 AWS 실제 캡처 근거 색인

이우빈이 `파이널 프로젝트`에 공유한 실제 첨부에서 AWS 파트의 실행 결과·상태·미완료 경계를 확인했다. 아래 21장은 원본 화면을 직접 확인한 뒤 민감정보를 불투명 검정 사각형으로 제거한 사본이다. 이미지 생성이나 성공 화면 재구성은 하지 않았다. 모든 사본은 원본 해상도를 유지하고, 마스킹 영역 밖의 디코딩된 RGB 픽셀이 원본과 일치하며, PNG 메타데이터가 비어 있는지 확인했다.

수집 범위는 한국 날짜 **2026-12-02 00:00~17:05**에 해당 프로젝트에 업로드된 첨부 목록이다. 목록은 109개(실제 이미지 104개, 텍스트 1개, ZIP 2개, DOCX 1개, Markdown 1개)가 반환되었고 다음 페이지·경고는 없었다. 이 범위 밖 첨부나 모든 과거 대화의 완전 수집을 뜻하지 않는다. 업로드 시각은 실행 시각과 구분한다.

팀이 이미 올린 성능·CloudWatch 캡처는 [CI/CD 32장 색인](../../cicd/evidence/1202-afternoon-screenshot-index.md)과 [성능 결과](../../cicd/verification/1202-performance-final.md)를 재사용한다. 발표/보고서 파일이나 자동화 예시 화면은 AWS 구축 성공의 원본 근거로 사용하지 않았다.

## 증거별 확인점

| 번호 | 원본 첨부 | 업로드 시각 (KST) | 확인점 | 증명 범위와 한계 |
|---:|---|---|---|---|
| 1 | `image(20261202-001334).png` | 09:13:34 | [Ansible EC2의 STS assumed-role과 notice Pod 4개 Running 확인](1202-ansible-sts-pods-masked.png) | smoke-ansible-role 주체와 시점별 4개 Pod 1/1 Running·재시작 0. 다른 API의 권한이나 이후 배포까지 증명하지 않음. |
| 2 | `image(20261202-001629).png` | 09:16:28 | [Ansible 실행 주체에서 Kubernetes 최소 권한 허용 7건·차단 3건 확인](1202-ansible-rbac-allow7-deny3-masked.png) | CronJob 개별 get/patch, Job get/list/watch, PDB get/list yes. CronJob 전체 patch·개별 delete·Job create no. 명시된 요청만 검증. |
| 3 | `image(20261202-001657).png` | 09:16:56 | [Descheduler 실제 실행 옵션·완료 Job·PDB 상태 확인](1202-descheduler-jobs-pdb-masked.png) | CronJob */5·Asia/Seoul·Suspend False, dry-run=false, Job 3개 Complete 1/1, 두 PDB minAvailable1/allowedDisruptions1. 장애 복구 실험 자체를 증명하지 않음. |
| 4 | `image(20261202-002239).webp` | 09:22:38 | [RequestedRegion 문맥을 넣은 HTTPS Listener ModifyListener IAM 시뮬레이션](1202-iam-https-listener-allowed-masked.png) | elasticloadbalancing:ModifyListener allowed와 MissingContextValues=[]. IAM 정책 시뮬레이션이며 실제 리스너 변경 실행 결과가 아님. 포트 매핑은 앞선 002142 원본과 대조. |
| 5 | `image(20261202-002252).webp` | 09:22:51 | [HTTP Listener의 ModifyListener 차단 시뮬레이션](1202-iam-http-listener-denied-masked.png) | HTTP 대상 implicitDeny와 MissingContextValues=[]. 정책 시뮬레이션 결과로서 실제 변경 요청 실패까지 증명하지 않음. 포트 매핑은 앞선 002142 원본과 대조. |
| 6 | `image(20261202-013246).png` | 10:32:45 | [Webhook 값을 출력하지 않고 Kubernetes Secret 생성](1202-slack-secret-created-masked.png) | read -s와 임시파일을 사용한 Secret 생성 및 Opaque/data1 확인. 값은 화면에 나타나지 않음. Secret 데이터 원문은 저장하지 않음. |
| 7 | `image(20261202-014251).png` | 10:42:50 | [Blue/Green 모두 Secret 참조와 실행 컨테이너 환경 변수 존재 확인](1202-slack-env-blue-green-masked.png) | 두 Deployment 2/2, 네 Pod 1/1 Running·재시작0, SLACK_WEBHOOK_URL→smoke-slack/SLACK_WEBHOOK_URL, 네 컨테이너 값 존재 OK. 알림 전송 기능 전체 성공과는 구분. |
| 8 | `image(20261202-014325).png` | 10:43:23 | [Pod에서 Slack 도메인 outbound와 공개 앱 health/notices 응답 확인](1202-slack-egress-public-health-masked.png) | hooks.slack.com 루트 HTTP302와 공개 /health·/notices HTTP200. Webhook 실제 메시지 수신이나 부하 시험 성공을 증명하지 않음. |
| 9 | `image(20261202-025926).webp` | 11:59:25 | [비용 리포트 Lambda 수동 테스트 및 Slack HTTP200](1202-lambda-cost-manual-success-masked.png) | Test Event Succeeded, ok=true/slack_status200/ce_pages1, total80.24/support29.97. 정기 Scheduler 자동 실행 성공이 아님. 11:15 확보 ZIP과 최종 실행 코드의 버전 차이는 별도 명시. |
| 10 | `image(20261202-030827).webp` | 12:08:26 | [비용 리포트 Scheduler 활성 상태와 반복 주기 확인](1202-cost-scheduler-enabled-masked.png) | smoke-cost-report-4h 활성, rate(4 hours), Asia/Seoul, 생성 12:06:01KST. 자동 트리거의 실행 성공·재시도·DLQ 검증은 이 화면으로 확인 불가. |
| 11 | `image(20261202-031602).png` | 12:16:01 | [AWS Budgets 알림 세 종류의 SNS 구독 확인](1202-budgets-sns-three-notifications-masked.png) | ACTUAL80%, FORECASTED100%, ACTUAL100% 각각 SNS smoke-alerts 등록 조회. 세 종류 모두 실제 발생했다고 뜻하지 않음. |
| 12 | `image(20261202-031730).webp` | 12:17:30 | [실제 AWS Budgets Slack 알림 수신](1202-budgets-slack-alert-received-masked.png) | 12:14 Slack Amazon Q 메시지: 예산20USD/알림임계16USD/실제33.52USD. 예산 조정·자동 비용 절감·환불은 증명하지 않음. |
| 13 | `image(20261202-031746).webp` | 12:17:46 | [지원 요금 분리 후 실제 수신한 비용 Slack 메시지](1202-cost-report-slack-corrected-masked.png) | 12:06KST 메시지: 누적80.24/Support29.97/제외비용50.27/평균6.28/설정크레딧160/추정잔여79.76USD. Cost Explorer 기반 추정으로 실제 크레딧 잔액이나 환불 확정이 아님. |
| 14 | `image(20261202-034616).png` | 12:46:15 | [MariaDB 실제 SQL로 연결 제한과 누적 상태 조회](1202-rds-sql-limits-counters-masked.png) | MariaDB10.11.19, max_connections30, max_user_connections0, connect_timeout10, wait_timeout28800. 누적 Aborted_connects4732/Connection_errors_max_connections2500/Max_used_connections33, 현재 Threads_connected3/Threads_running1. 특정 시험 구간의 증가량·원인으로 단정하지 않음. |
| 15 | `image(20261202-034822).png` | 12:48:21 | [SQL UTC 측정 시각과 연결 누적값 보존](1202-rds-sql-measured-at-masked.png) | 2026-12-02 03:47:56UTC, Connections412811·Threads_connected3, 오류누적2500/4732. 누적 집계의 시각 보완용이며 부하 구간 delta는 아님. |
| 16 | `image(20261202-051131).webp` | 14:11:30 | [RDS 자동 백업 보존과 사용 가능한 스냅샷 확인](1202-rds-backups-snapshots-masked.png) | 자동 백업 활성화1Day, 최근 복원 가능 시각12/2 14:05KST, 자동 스냅샷3개 사용 가능. 실제 복원 리허설 성공·Multi-AZ는 이 화면으로 증명하지 않음. |
| 17 | `image(20261202-051244).webp` | 14:12:43 | [Redis 실제 엔진·노드 수와 HA 미구현 상태 확인](1202-redis-single-node-ha-disabled-masked.png) | Redis7.1.0/cache.t3.micro/Available/샤드1·노드1, 다중AZ·자동장애조치 비활성화, 전송·저장암호화 활성화. Redis HA 완성으로 기록하지 않음. |
| 18 | `image(20261202-054516).png` | 14:45:15 | [Blue/Green에서 동일 EFS 테스트 파일과 SHA256 확인](1202-efs-blue-green-sha256-masked.png) | 두 Deployment 실행 컨테이너가 같은37byte 문자열 파일을 읽고 동일 SHA256. S3/CloudFront는 후속 검증 이미지와 연결하며 동기화 예약 실행까지 의미하지 않음. |
| 19 | `image(20261202-054701).png` | 14:47:00 | [EFS→S3 단발 검증 Job 완료와 정기 CronJob 중지 상태](1202-s3-oneoff-job-cron-suspended-masked.png) | smoke-s3-sync-role 인계, 지정 테스트 파일 upload, Job Complete1/1·23s, 기존 CronJob Suspend=True. CronJob 재개/자동실행 성공을 주장하지 않음. |
| 20 | `image(20261202-055000).webp` | 14:49:59 | [S3 직접 접근 차단과 CloudFront 콘텐츠 동일성 확인](1202-s3-private-cloudfront-sha256-masked.png) | S3 직접HTTP403·CloudFrontHTTP200, 37byte 테스트 문자열과 EFS 동일 SHA256. 이 단일 객체에 대한 경로/무결성 검증. |
| 21 | `image(20261202-055441).webp` | 14:54:40 | [S3 테스트 객체 삭제 후 올바른 리전으로 목록 재조회](1202-storage-test-object-cleanup-masked.png) | 객체 삭제 후 초기 KeyCount None과 명시 리전·no-paginate 재조회 KeyCount0 모두 보존. CloudFront 캐시 무효화나 모든 데이터 정리를 뜻하지 않음. |

## 실제 캡처

### 1. Ansible EC2의 STS assumed-role과 notice Pod 4개 Running 확인

smoke-ansible-role 주체와 시점별 4개 Pod 1/1 Running·재시작 0. 다른 API의 권한이나 이후 배포까지 증명하지 않음.

![증빙 1: Ansible EC2의 STS assumed-role과 notice Pod 4개 Running 확인](1202-ansible-sts-pods-masked.png)

### 2. Ansible 실행 주체에서 Kubernetes 최소 권한 허용 7건·차단 3건 확인

CronJob 개별 get/patch, Job get/list/watch, PDB get/list yes. CronJob 전체 patch·개별 delete·Job create no. 명시된 요청만 검증.

![증빙 2: Ansible 실행 주체에서 Kubernetes 최소 권한 허용 7건·차단 3건 확인](1202-ansible-rbac-allow7-deny3-masked.png)

### 3. Descheduler 실제 실행 옵션·완료 Job·PDB 상태 확인

CronJob */5·Asia/Seoul·Suspend False, dry-run=false, Job 3개 Complete 1/1, 두 PDB minAvailable1/allowedDisruptions1. 장애 복구 실험 자체를 증명하지 않음.

![증빙 3: Descheduler 실제 실행 옵션·완료 Job·PDB 상태 확인](1202-descheduler-jobs-pdb-masked.png)

### 4. RequestedRegion 문맥을 넣은 HTTPS Listener ModifyListener IAM 시뮬레이션

elasticloadbalancing:ModifyListener allowed와 MissingContextValues=[]. IAM 정책 시뮬레이션이며 실제 리스너 변경 실행 결과가 아님. 포트 매핑은 앞선 002142 원본과 대조.

![증빙 4: RequestedRegion 문맥을 넣은 HTTPS Listener ModifyListener IAM 시뮬레이션](1202-iam-https-listener-allowed-masked.png)

### 5. HTTP Listener의 ModifyListener 차단 시뮬레이션

HTTP 대상 implicitDeny와 MissingContextValues=[]. 정책 시뮬레이션 결과로서 실제 변경 요청 실패까지 증명하지 않음. 포트 매핑은 앞선 002142 원본과 대조.

![증빙 5: HTTP Listener의 ModifyListener 차단 시뮬레이션](1202-iam-http-listener-denied-masked.png)

### 6. Webhook 값을 출력하지 않고 Kubernetes Secret 생성

read -s와 임시파일을 사용한 Secret 생성 및 Opaque/data1 확인. 값은 화면에 나타나지 않음. Secret 데이터 원문은 저장하지 않음.

![증빙 6: Webhook 값을 출력하지 않고 Kubernetes Secret 생성](1202-slack-secret-created-masked.png)

### 7. Blue/Green 모두 Secret 참조와 실행 컨테이너 환경 변수 존재 확인

두 Deployment 2/2, 네 Pod 1/1 Running·재시작0, SLACK_WEBHOOK_URL→smoke-slack/SLACK_WEBHOOK_URL, 네 컨테이너 값 존재 OK. 알림 전송 기능 전체 성공과는 구분.

![증빙 7: Blue/Green 모두 Secret 참조와 실행 컨테이너 환경 변수 존재 확인](1202-slack-env-blue-green-masked.png)

### 8. Pod에서 Slack 도메인 outbound와 공개 앱 health/notices 응답 확인

hooks.slack.com 루트 HTTP302와 공개 /health·/notices HTTP200. Webhook 실제 메시지 수신이나 부하 시험 성공을 증명하지 않음.

![증빙 8: Pod에서 Slack 도메인 outbound와 공개 앱 health/notices 응답 확인](1202-slack-egress-public-health-masked.png)

### 9. 비용 리포트 Lambda 수동 테스트 및 Slack HTTP200

Test Event Succeeded, ok=true/slack_status200/ce_pages1, total80.24/support29.97. 정기 Scheduler 자동 실행 성공이 아님. 11:15 확보 ZIP과 최종 실행 코드의 버전 차이는 별도 명시.

![증빙 9: 비용 리포트 Lambda 수동 테스트 및 Slack HTTP200](1202-lambda-cost-manual-success-masked.png)

### 10. 비용 리포트 Scheduler 활성 상태와 반복 주기 확인

smoke-cost-report-4h 활성, rate(4 hours), Asia/Seoul, 생성 12:06:01KST. 자동 트리거의 실행 성공·재시도·DLQ 검증은 이 화면으로 확인 불가.

![증빙 10: 비용 리포트 Scheduler 활성 상태와 반복 주기 확인](1202-cost-scheduler-enabled-masked.png)

### 11. AWS Budgets 알림 세 종류의 SNS 구독 확인

ACTUAL80%, FORECASTED100%, ACTUAL100% 각각 SNS smoke-alerts 등록 조회. 세 종류 모두 실제 발생했다고 뜻하지 않음.

![증빙 11: AWS Budgets 알림 세 종류의 SNS 구독 확인](1202-budgets-sns-three-notifications-masked.png)

### 12. 실제 AWS Budgets Slack 알림 수신

12:14 Slack Amazon Q 메시지: 예산20USD/알림임계16USD/실제33.52USD. 예산 조정·자동 비용 절감·환불은 증명하지 않음.

![증빙 12: 실제 AWS Budgets Slack 알림 수신](1202-budgets-slack-alert-received-masked.png)

### 13. 지원 요금 분리 후 실제 수신한 비용 Slack 메시지

12:06KST 메시지: 누적80.24/Support29.97/제외비용50.27/평균6.28/설정크레딧160/추정잔여79.76USD. Cost Explorer 기반 추정으로 실제 크레딧 잔액이나 환불 확정이 아님.

![증빙 13: 지원 요금 분리 후 실제 수신한 비용 Slack 메시지](1202-cost-report-slack-corrected-masked.png)

### 14. MariaDB 실제 SQL로 연결 제한과 누적 상태 조회

MariaDB10.11.19, max_connections30, max_user_connections0, connect_timeout10, wait_timeout28800. 누적 Aborted_connects4732/Connection_errors_max_connections2500/Max_used_connections33, 현재 Threads_connected3/Threads_running1. 특정 시험 구간의 증가량·원인으로 단정하지 않음.

![증빙 14: MariaDB 실제 SQL로 연결 제한과 누적 상태 조회](1202-rds-sql-limits-counters-masked.png)

### 15. SQL UTC 측정 시각과 연결 누적값 보존

2026-12-02 03:47:56UTC, Connections412811·Threads_connected3, 오류누적2500/4732. 누적 집계의 시각 보완용이며 부하 구간 delta는 아님.

![증빙 15: SQL UTC 측정 시각과 연결 누적값 보존](1202-rds-sql-measured-at-masked.png)

### 16. RDS 자동 백업 보존과 사용 가능한 스냅샷 확인

자동 백업 활성화1Day, 최근 복원 가능 시각12/2 14:05KST, 자동 스냅샷3개 사용 가능. 실제 복원 리허설 성공·Multi-AZ는 이 화면으로 증명하지 않음.

![증빙 16: RDS 자동 백업 보존과 사용 가능한 스냅샷 확인](1202-rds-backups-snapshots-masked.png)

### 17. Redis 실제 엔진·노드 수와 HA 미구현 상태 확인

Redis7.1.0/cache.t3.micro/Available/샤드1·노드1, 다중AZ·자동장애조치 비활성화, 전송·저장암호화 활성화. Redis HA 완성으로 기록하지 않음.

![증빙 17: Redis 실제 엔진·노드 수와 HA 미구현 상태 확인](1202-redis-single-node-ha-disabled-masked.png)

### 18. Blue/Green에서 동일 EFS 테스트 파일과 SHA256 확인

두 Deployment 실행 컨테이너가 같은37byte 문자열 파일을 읽고 동일 SHA256. S3/CloudFront는 후속 검증 이미지와 연결하며 동기화 예약 실행까지 의미하지 않음.

![증빙 18: Blue/Green에서 동일 EFS 테스트 파일과 SHA256 확인](1202-efs-blue-green-sha256-masked.png)

### 19. EFS→S3 단발 검증 Job 완료와 정기 CronJob 중지 상태

smoke-s3-sync-role 인계, 지정 테스트 파일 upload, Job Complete1/1·23s, 기존 CronJob Suspend=True. CronJob 재개/자동실행 성공을 주장하지 않음.

![증빙 19: EFS→S3 단발 검증 Job 완료와 정기 CronJob 중지 상태](1202-s3-oneoff-job-cron-suspended-masked.png)

### 20. S3 직접 접근 차단과 CloudFront 콘텐츠 동일성 확인

S3 직접HTTP403·CloudFrontHTTP200, 37byte 테스트 문자열과 EFS 동일 SHA256. 이 단일 객체에 대한 경로/무결성 검증.

![증빙 20: S3 직접 접근 차단과 CloudFront 콘텐츠 동일성 확인](1202-s3-private-cloudfront-sha256-masked.png)

### 21. S3 테스트 객체 삭제 후 올바른 리전으로 목록 재조회

객체 삭제 후 초기 KeyCount None과 명시 리전·no-paginate 재조회 KeyCount0 모두 보존. CloudFront 캐시 무효화나 모든 데이터 정리를 뜻하지 않음.

![증빙 21: S3 테스트 객체 삭제 후 올바른 리전으로 목록 재조회](1202-storage-test-object-cleanup-masked.png)

## 해석 시 주의할 연결 관계

- **Budgets와 Lambda는 다른 알림 경로다.** 12:14 표시의 Amazon Q Slack 메시지는 예산 20 USD·80% 임계 16 USD·실제 33.52 USD의 예산 알림 수신이다. 세 조건이 SNS에 등록되었다는 조회와 연결하되, FORECASTED 100%와 ACTUAL 100%도 실제 발생·수신했다고 해석하지 않는다.
- **비용 Lambda 최종 소스와 확보 원문의 버전은 다를 수 있다.** 11:15:58 KST 공유 ZIP과 11:59 수동 실행의 필드가 다르다. 후속 추가 회수한 [v3 제공 코드](../operations/cost-report/latest-available-v3/README.md)는 실행 화면과 구조가 부합하지만 실제 AWS 배포 패키지의 동일성은 확인하지 않았다. 12:06 비용 메시지와 Scheduler 활성 화면만으로 정기 트리거 성공을 확정하지 않는다.
- **SQL 누적 오류는 특정 부하 구간의 증가량이 아니다.** `Connection_errors_max_connections=2500`은 실행 시점의 누적 상태다. 특정 시험의 원인 판정에는 그 구간의 로그·전후 차이가 별도로 필요하다.
- **스토리지 검증은 단발 Job으로 수행했다.** EFS→S3→CloudFront 테스트 객체 경로와 SHA256은 확인되었지만 기존 동기화 CronJob은 `Suspend=True`로 유지됐다. 테스트 객체의 S3 목록 재조회는 0이었다.
- **RDS 자동 백업과 Redis HA의 상태를 구분한다.** RDS 자동 백업 1일·스냅샷 3개 사용 가능을 확인했다. 실제 복원 리허설은 이 자료에 없으며 Redis 다중 AZ·자동 장애 조치는 비활성화 상태다.

## 파일 무결성

아래 SHA-256은 마스킹된 공개 PNG 사본의 해시다. 원본·검정 마스크 밖 픽셀 비교와 개별 시각 검토를 모두 통과했다. 원본 비공개 첨부의 민감정보와 원본 파일은 이 색인에 포함하지 않는다.

| 파일 | PNG 바이트 | SHA-256 |
|---|---:|---|
| `1202-ansible-sts-pods-masked.png` | 13310 | `91ccdccef5597c0c8d2e7c6d8a2c758dc4fb9d40d7a4f76a1dfc4dddc5156472` |
| `1202-ansible-rbac-allow7-deny3-masked.png` | 19222 | `fa226968568c3b8a01252126455ef0d9e581fc7189e3311d051381cd146506d1` |
| `1202-descheduler-jobs-pdb-masked.png` | 27895 | `4679b7fa0ee1d879b99518702a55f97e0cb857e469511b89681791c56aa2db16` |
| `1202-iam-https-listener-allowed-masked.png` | 229040 | `d20066183dcafaa79203a414e07d629efa643f202e49962496924132b2a31e78` |
| `1202-iam-http-listener-denied-masked.png` | 73321 | `128f924a062ed71d1780b68a0e2c82c6e4022428bccf18bff6958f4ee78a1e8a` |
| `1202-slack-secret-created-masked.png` | 33111 | `64e5c6b7766fecf280c03ae614aa618678eb810c0200034a96649afb0a0f3d81` |
| `1202-slack-env-blue-green-masked.png` | 54325 | `ff19b15bb7ef9af43ebcace66bafa21c2fe02115a963a725c864ef6507feb029` |
| `1202-slack-egress-public-health-masked.png` | 21698 | `b83d3e2841fb3d89aeadc17cd8447f1348e0464b9ba4732ec97c42dd4a3a1e42` |
| `1202-lambda-cost-manual-success-masked.png` | 83852 | `921969fe8123dc20dc2bd5335086cbed34448da590aaa61b4e9b920da654e051` |
| `1202-cost-scheduler-enabled-masked.png` | 139146 | `50343c6c9ec714b8240cce5b8f1b883f95a3d09ee8a06f12f101e2abc9d1abd9` |
| `1202-budgets-sns-three-notifications-masked.png` | 56127 | `93fe3ea03b2bc523cd14edf36fd3ca6c4f3aa1b04906c1d3c70b686188212b02` |
| `1202-budgets-slack-alert-received-masked.png` | 99542 | `cf40fec129f960812e6948af55410f71e276ff543f32e005ee2eec3861539ca6` |
| `1202-cost-report-slack-corrected-masked.png` | 162193 | `70520b9997c8b07be8ce55b080fc3fc5ce8c732749bb4728c069a7bed09b2504` |
| `1202-rds-sql-limits-counters-masked.png` | 41420 | `b3501765fd265f98798128a526c33e3881e0dfb8848ea69889748504ee0b792d` |
| `1202-rds-sql-measured-at-masked.png` | 16474 | `ca1d17e2259499d1ea6449c7d32e3ce6038eccd32a6534faa7ea537e5ebac4a9` |
| `1202-rds-backups-snapshots-masked.png` | 359893 | `a8fcbec39ddf3991364166cb4218eae8b0a9751e6e18e013f9f1723d348f05d9` |
| `1202-redis-single-node-ha-disabled-masked.png` | 122308 | `46c7fb455a835b3522d0d9e2d903f3fa380dc6953ae036d82f3f496c1f9029ab` |
| `1202-efs-blue-green-sha256-masked.png` | 45392 | `14579a1d693a3d183d00669e3f9aa254350932ce73dfd29a6072be818c66460a` |
| `1202-s3-oneoff-job-cron-suspended-masked.png` | 37066 | `99767b4700529428574f9fb1d781817c282f49573c678758a30b306dbb0eab4f` |
| `1202-s3-private-cloudfront-sha256-masked.png` | 172757 | `6b71e3c99057c197774abe7d3178d975e580dd54e37c2bf74e145aca736a91ea` |
| `1202-storage-test-object-cleanup-masked.png` | 158790 | `57e4741f16f6f77bdb849c534ee19330fcab6e5ac38463c71effce5d5b04e0b5` |
