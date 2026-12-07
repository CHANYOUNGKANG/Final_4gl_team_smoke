# AWS 작업일지

담당자: **이우빈 · AWS 클라우드 인프라**

이 문서는 날짜별 수행 기록을 최신 날짜부터 누적한다. 실제 실행 결과, 사용자 완료 보고, 팀원 인계 결과, 설계·계획을 구분한다. 실제 환경에서 실행하지 않은 코드나 확보하지 못한 출력은 실행 기록으로 작성하지 않는다.

[AWS 현황](README.md) · [공통 요구사항](../docs/requirements/README.md) · [IP·통신 설계](../docs/architecture/ip-plan.md) · [진행률 기준](../docs/progress/README.md)

---

## 2026-12-07 — 종료 정리 및 최종 발표 자료 대조

- **실제 원문:** 프로젝트 첨부 텍스트 2개(117행/206행)를 열람했다. root에서 Terraform 경로가 없어 state 없음 및 No changes가 나온 오류와 kubectl context 미설정을 확인. ec2-user 실제 경로에서는 EKS state 2개, Ansible state 1개 및 destroy 계획 1개 확인. EKS Helm dependency lock 오류는 당시 미해결 출력이다. 삭제 전 EKS 워커 2대 Ready, TGB 2개, PV/PVC 5Gi RWX Bound·Retain, CronJob 2개 Suspend=True·Active=0 확인.
- **후속 보고:** 15:28:57 KST 사용자 최종 CLI 결과의 검색 요약은 주요 AWS 자원 없음·Backup 복구지점 0·기본 VPC 잔존. 명령별 최종 출력 전문 미확보로 독립 검증 완료가 아니다. 15:39:24 Support 예외 해지 요청 답변 제출, 최종 승인·환불 미확인. Cloudflare는 팀원 범위.
- **발표 산출물:** 89장 PPT 파싱 본문 및 낭독용 TXT 82행을 대조. 담당 33~50장·70~71장, 약 8분 목표(영상 160초 계획). [PR #83](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/83) 및 최신 main의 발표 HTML 원고 반영 확인. 93장 제출본과 번호 구분.
- **범위:** 종료 정리와 산출물 문서화이며 이번 게시에서 AWS 재실행 없음. 과거 구축 점수 8/8 유지; 가동 상태나 최종 비용 0을 보장하지 않는다.
- **다음 작업:** 지원팀 승인·청구 반영, Route 53/CloudFront/ALB/NAT/EIP 등 글로벌·리전별 최종 목록 및 IAM 잔여 권한 확인, 발표 준비. 기존 실행 증거 보존.
- **증빙:** [상세 정리](operations/1207-closeout-and-presentation.md) · [실제 삭제 전 출력 발췌](verification/1207-cleanup-preflight-observed.log) · [공동 일지](../docs/daily/1207.md). 신규 이미지 0장, 미검수 PPT 및 원본 로그 미게시.

## 2026-12-05 — 개인 시연 합본 및 공개 첨부 재확인 (12/06 회수)

- **실제로 확인한 결과:** 합본 MP4 115초, 23개 샘플 프레임·110초 원본 프레임 확인. Fedora 시험 브랜치 로컬·원격 SHA 일치, VPC 두 AZ 앱 서브넷, Blue/Green 각 READY 2/2 표시, 과거 12/01 Pod 재분산·11/27 이관 수치 활용. 23:53:28 KST 다운로드 비교 화면에서 189,525 bytes 및 전체 SHA-256 일치, 11/27 기준과 동일.
- **범위:** 새 합본과 후속 파일 비교 화면의 기록이다. 영상 속 과거 시험의 신규 실행·운영 배포로 계산하지 않았다. 신규 AWS 설정 변경 미확인, 점수 유지.
- **막힌 부분:** JPG 원본과 장비 설정 전문 미확보, 개별 녹화본 목록 확인만, 영상 전수 공개 검수 전 원본 미게시.
- **다음 작업:** 팀 합본 연결·자막/실측 출처·보안 확인, 운영 권한/비용 후속.
- **증빙 1:** [상세 기록](operations/1205-demo-final-review.md) · [공동 일지](../docs/daily/1205.md) · 실제 합본 110초 결과 표시줄(자른 흑백 PNG, 전체 해시 전사는 상세 기록).

![12/05 결과 표시줄](evidence/1205-demo-download-hash-status-masked.png)

## 2026-12-04 — DAY 7 팀 합본·시연 영상 준비

- **실제로 확인한 자료:** 93장 합본, 우빈 매뉴얼 21쪽과 공통 매뉴얼 11쪽의 본문, 관련 파일 목록. AWS 35~46, 담당 12장면(필수 4/공동 3/기록 5)을 [촬영 준비](operations/1204-demo-preparation.md)에 연결했다.
- **범위:** 신규 AWS 실행·영상 촬영 완료 미확인. 기존 실행 근거 재사용, 신규 운영 변경은 팀 승인 후 진행.
- **막힌 부분:** PPT/ZIP/캡처 공개 검수·반출 미완료. 12/03 저녁 실제 화면은 아래 날짜에 보완했다.
- **다음 작업:** 필수 장면 촬영, 준호·찬영과 동일 사건 식별값/승인 확인, 기존 운영 검증 후속. AWS1~4 점수 유지.
- **증빙:** [공동 일지](../docs/daily/1204.md) · [발표 후보](../docs/presentation/README.md). 신규 이미지 0장.

## 2026-12-03 — DAY 6 AWS 발표 자료 제작·검토

- **실제로 확인한 자료:** AWS-Speaker-Notes.pdf(19쪽), AWS-Rehearsal.pdf(20쪽)의 발표 구성 및 텍스트, 팀 결과보고서 앞부분. 본문 AWS-01~09, 상세 자료 9개, 7분30초 연습 구성과 기존 실행 근거를 [발표 검토 기록](operations/1203-presentation-review.md)에 연결했다.
- **범위:** Slack 전달·수신은 팀 공통 발표로 분리하고, AWS는 CloudWatch 감시·경보 상태 중심으로 설명한다. 11/27 이관·12/01 워커·12/02 공동 검증은 이전 실측이며 오늘의 신규 구축이 아니다.
- **막힌 부분:** 당일 신규 AWS 터미널/콘솔 실행·IAM 회수·Scheduler 자동 호출 원문은 검색에서 확인되지 않았다. 전체 프로젝트 대화와 PDF/ZIP 모든 화면을 검수한 것이 아니므로 원본 발표 파일 및 신규 PNG는 공개하지 않는다.
- **다음 작업:** 팀 결과보고서에 AWS 발표 자료 통합·최종 화면 보안 검토; 기존 DAY5 운영 검증 후속 및 팀 일정 확인. AWS1~4 점수 및 기존 증빙 유지.
- **증빙:** [발표 후보 및 출처](../docs/presentation/README.md) · [공동 일지](../docs/daily/1203.md) · [DAY5 원본 색인](verification/1202-source-index.md). 신규 이미지 0장, 기존 마스킹 자료 재사용.

### 12/04 회수 보완 — 12/03 저녁 실제 서비스 파일 확인

[공개 다운로드 재검증](operations/1203-public-download-recheck.md): 실제 화면 8개 열람, 대표 5개 선정. 목록 15건, 기존 글·다운로드 및 21:20:17 표시 검증 화면에서 원본/다운로드 189,525 bytes 및 SHA-256 전체 일치·PASS 확인. 기존 11/27 기준값과 대조했으며 12/04 새 실행이 아니다. 원본 반출 제한으로 마스킹 PNG 미게시; 전사와 출처만 남겼다. 기존 AWS3 2점 유지.

## 2026-12-02 — DAY 5 AWS 권한·HTTPS 공동 검증·성능 분석·비용 알림

### 당일 수행 결과와 이번 게시 범위

작업일은 **2026-12-02 KST**다. 당일 프로젝트 대화의 사용자 출력, 실제 첨부104이미지·CloudWatch 텍스트·Lambda ZIP, 최신 main의 팀 로그를 대조했다. 이번 게시에서는 AWS21캡처, 461행 지표 CSV/원문, SQL 화면 전사, 확보 당시 Lambda 코드와 상세 기록을 추가한다. AWS 인프라 명령·부하 시험을 이번 게시 과정에서 새로 실행한 것은 아니다. 이전 날짜의 성공을 당일 새 구축으로 반복 기록하지 않는다.

[권한·HTTPS·문의 인계](infrastructure/1202-permissions-and-release.md) · [성능·CPU·DB 분석](operations/1202-performance-and-cpu.md) · [비용·Budgets](operations/1202-cost-monitoring.md) · [EFS/S3·백업 상태](operations/1202-storage-and-recovery.md) · [원문·시각 색인](verification/1202-source-index.md).

### 목적·환경과 실제 순서

전날의 권한·HTTPS 미확인 항목을 실제 Ansible 세션과 팀 전환 시험으로 보완하고, 부하 시험의 실패를 AWS 지표·DB 한도·CPU 누적값과 대조했다. Cost Explorer/SSM/Lambda는 비용 보고를, Scheduler는 반복 실행 설정을, Budgets/SNS/Amazon Q는 별도의 예산 경보 경로를 맡는다. EFS/S3/CloudFront는 공유 첨부의 동기화와 공개 전달 경로다. [공용 아키텍처](../docs/architecture/README.md)·[IP 계획](../docs/architecture/ip-plan.md)을 재사용하며 임의 구성 변경은 하지 않았다.

리전 ap-northeast-2, Ansible 주체 ansadmin/smoke-ansible-role, 관리 ec2-user, namespace notice/kube-system을 구분한다. 실제 SQL 배너는 MariaDB10.11.19, Redis 화면은7.1.0/cache.t3.micro다. Lambda 확보 소스의 Python3.12 표기는 소스 설명이며 실행 환경 전체 실측 버전으로 확대하지 않는다. 기존 두 AZ EKS·TLS·Descheduler0.37.0 기반을 사용했고 확인되지 않은 도구 버전은 추가하지 않았다.

| 단계 | 당일 확인 결과 | 근거·해석 |
| --- | --- | --- |
| 오전 권한 인계 | 실제 Ansible RBAC yes7/no3, IAM 443 allowed/80 implicitDeny·MissingContextValues[] | [실제 화면·명령](infrastructure/1202-permissions-and-release.md). 전체 최소권한 완료와 구분 |
| HTTPS 공동 시험 | 22.52/25.02초, 23.38/25.09초 전환/복귀, 신규 전환23.55초, CSV합계698/698 | 강찬영 실제 로그3개·CSV3개 재집계. 합성 실패 뒤 실제 라우팅 복귀, AWS2 근거 연결 |
| 문의 Slack | Secret/양 슬롯 참조/Pod egress 확인, 후속 서버 PR67 실제 문의#13 수신 | [서버 실제 기록](../server/verification/1202-ops-check.md). 세부 기능·수신은 공동 연동 결과 |
| 비용·예산 | Lambda 수동 Succeeded/Slack200, rate4h 활성, Budgets ACTUAL80% 실제 Slack12:14 수신 | [상세](operations/1202-cost-monitoring.md). Scheduler 자동 호출·환불 완료와 구분 |
| 초기 1000VU 조사 | Target5XX4618, SQL max_connections30·누적 오류, Worker/RDS/Redis/ALB461지표 | [원문 CLI](verification/1202-cloudwatch-cli-observed.log), [CSV](verification/1202-cloudwatch-observed.csv), [SQL](verification/1202-rds-sql-observed.log). 누적 오류를 단일 시험 원인으로 단정하지 않음 |
| EFS/S3 재검증 | Blue/Green 동일37byte/SHA, 단발Job23초, S3직접403/CloudFront200·SHA일치, 테스트prefix삭제확인 | [스토리지](operations/1202-storage-and-recovery.md). CronJob은 suspend=True, 전체 버킷 삭제/복원 검증 아님 |
| 최종 성능 공동 분석 | 1000VU55095·1500VU83183 PASS, 2000VU17896 중636 status0·약12초 중단 | [팀 결과](../cicd/verification/1202-performance-final.md). 최종Blue72c29ee, CPU500m. AWS는 지표/DB한도/CPU자료 담당 |
| CPU333초 관측 | periods2722, throttled203=7.46%, 누적제한시간차13.199781초, 동일컨테이너·restart0 | 사용자16:05:52 메시지/PR64, 60초 k6만의 구간 아님. 실제PC파일은 미확보 |

### 오류·해결과 미확인 범위

초기 1000VU의 HTTP503 4618건 이후 서버 PR63이 Redis pool/HikariCP를 개선했고 CI/CD가 배포·Redis 환경 누락을 복구했다. 최종1000VU의503은0건이지만 5021건+응답미수신5건은 남았다.1500VU는 실패58건으로 임계치 내 PASS,2000VU는636건 응답미수신으로 FAIL다.500m→1000m A/B만으로 성능 향상을 확정하지 않았고500m로 복원됐다. [분석과 측정 구간](operations/1202-performance-and-cpu.md)을 따른다.

초기 비용 ZIP은 그대로 보존했다. 예약 PR #68의 출처를 따라 추가 회수한 [v3 코드](operations/cost-report/latest-available-v3/README.md)는 이전 대화에서 생성·제공된 전문7130bytes이며 Support 분리·로그·계산이 실제 화면과 부합한다. AWS 배포 패키지와 바이트 동일성은 미확인이다. 누적80.24USD/Support29.97USD/추정잔여79.76USD는 표시 기준의 비용·설정값 계산이며 실제 크레딧 잔액·환불 확정이 아니다. 예산 경보의33.52USD와 기간·필터가 다른 비용 리포트80.24USD를 동일 기준으로 빼지 않는다. Redis는 단일 노드·Multi-AZ/자동failover 비활성이고 RDS 자동백업은1일·스냅샷3개 조회다. 당일 복원 시험으로 기재하지 않는다.

### 실제 캡처 21장 — 목적·확인점·범위

기존42장을 보존하고 신규21장을 추가했다. 업로드 시각·원본 파일명·보안 처리 방식은 [색인](evidence/1202-evidence-index.md)에 있다. 아래 상대경로는 실제 마스킹 사본이다. 팀 성능32캡처와 문의 수신 화면은 기존 경로로 재사용한다.

| 번호 | 실제 화면 | 확인점·증명 범위 |
| --- | --- | --- |
| 1 | [Ansible EC2의 STS assumed-role과 notice Pod 4개 Running 확인](evidence/1202-ansible-sts-pods-masked.png) | smoke-ansible-role 주체와 시점별 4개 Pod 1/1 Running·재시작 0. 다른 API의 권한이나 이후 배포까지 증명하지 않음. |
| 2 | [Ansible 실행 주체에서 Kubernetes 최소 권한 허용 7건·차단 3건 확인](evidence/1202-ansible-rbac-allow7-deny3-masked.png) | CronJob 개별 get/patch, Job get/list/watch, PDB get/list yes. CronJob 전체 patch·개별 delete·Job create no. 명시된 요청만 검증. |
| 3 | [Descheduler 실제 실행 옵션·완료 Job·PDB 상태 확인](evidence/1202-descheduler-jobs-pdb-masked.png) | CronJob */5·Asia/Seoul·Suspend False, dry-run=false, Job 3개 Complete 1/1, 두 PDB minAvailable1/allowedDisruptions1. 장애 복구 실험 자체를 증명하지 않음. |
| 4 | [RequestedRegion 문맥을 넣은 HTTPS Listener ModifyListener IAM 시뮬레이션](evidence/1202-iam-https-listener-allowed-masked.png) | elasticloadbalancing:ModifyListener allowed와 MissingContextValues=[]. IAM 정책 시뮬레이션이며 실제 리스너 변경 실행 결과가 아님. 포트 매핑은 앞선 002142 원본과 대조. |
| 5 | [HTTP Listener의 ModifyListener 차단 시뮬레이션](evidence/1202-iam-http-listener-denied-masked.png) | HTTP 대상 implicitDeny와 MissingContextValues=[]. 정책 시뮬레이션 결과로서 실제 변경 요청 실패까지 증명하지 않음. 포트 매핑은 앞선 002142 원본과 대조. |
| 6 | [Webhook 값을 출력하지 않고 Kubernetes Secret 생성](evidence/1202-slack-secret-created-masked.png) | read -s와 임시파일을 사용한 Secret 생성 및 Opaque/data1 확인. 값은 화면에 나타나지 않음. Secret 데이터 원문은 저장하지 않음. |
| 7 | [Blue/Green 모두 Secret 참조와 실행 컨테이너 환경 변수 존재 확인](evidence/1202-slack-env-blue-green-masked.png) | 두 Deployment 2/2, 네 Pod 1/1 Running·재시작0, SLACK_WEBHOOK_URL→smoke-slack/SLACK_WEBHOOK_URL, 네 컨테이너 값 존재 OK. 알림 전송 기능 전체 성공과는 구분. |
| 8 | [Pod에서 Slack 도메인 outbound와 공개 앱 health/notices 응답 확인](evidence/1202-slack-egress-public-health-masked.png) | hooks.slack.com 루트 HTTP302와 공개 /health·/notices HTTP200. Webhook 실제 메시지 수신이나 부하 시험 성공을 증명하지 않음. |
| 9 | [비용 리포트 Lambda 수동 테스트 및 Slack HTTP200](evidence/1202-lambda-cost-manual-success-masked.png) | Test Event Succeeded, ok=true/slack_status200/ce_pages1, total80.24/support29.97. 정기 Scheduler 자동 실행 성공이 아님. 11:15 확보 ZIP과 최종 실행 코드의 버전 차이는 별도 명시. |
| 10 | [비용 리포트 Scheduler 활성 상태와 반복 주기 확인](evidence/1202-cost-scheduler-enabled-masked.png) | smoke-cost-report-4h 활성, rate(4 hours), Asia/Seoul, 생성 12:06:01KST. 자동 트리거의 실행 성공·재시도·DLQ 검증은 이 화면으로 확인 불가. |
| 11 | [AWS Budgets 알림 세 종류의 SNS 구독 확인](evidence/1202-budgets-sns-three-notifications-masked.png) | ACTUAL80%, FORECASTED100%, ACTUAL100% 각각 SNS smoke-alerts 등록 조회. 세 종류 모두 실제 발생했다고 뜻하지 않음. |
| 12 | [실제 AWS Budgets Slack 알림 수신](evidence/1202-budgets-slack-alert-received-masked.png) | 12:14 Slack Amazon Q 메시지: 예산20USD/알림임계16USD/실제33.52USD. 예산 조정·자동 비용 절감·환불은 증명하지 않음. |
| 13 | [지원 요금 분리 후 실제 수신한 비용 Slack 메시지](evidence/1202-cost-report-slack-corrected-masked.png) | 12:06KST 메시지: 누적80.24/Support29.97/제외비용50.27/평균6.28/설정크레딧160/추정잔여79.76USD. Cost Explorer 기반 추정으로 실제 크레딧 잔액이나 환불 확정이 아님. |
| 14 | [MariaDB 실제 SQL로 연결 제한과 누적 상태 조회](evidence/1202-rds-sql-limits-counters-masked.png) | MariaDB10.11.19, max_connections30, max_user_connections0, connect_timeout10, wait_timeout28800. 누적 Aborted_connects4732/Connection_errors_max_connections2500/Max_used_connections33, 현재 Threads_connected3/Threads_running1. 특정 시험 구간의 증가량·원인으로 단정하지 않음. |
| 15 | [SQL UTC 측정 시각과 연결 누적값 보존](evidence/1202-rds-sql-measured-at-masked.png) | 2026-12-02 03:47:56UTC, Connections412811·Threads_connected3, 오류누적2500/4732. 누적 집계의 시각 보완용이며 부하 구간 delta는 아님. |
| 16 | [RDS 자동 백업 보존과 사용 가능한 스냅샷 확인](evidence/1202-rds-backups-snapshots-masked.png) | 자동 백업 활성화1Day, 최근 복원 가능 시각12/2 14:05KST, 자동 스냅샷3개 사용 가능. 실제 복원 리허설 성공·Multi-AZ는 이 화면으로 증명하지 않음. |
| 17 | [Redis 실제 엔진·노드 수와 HA 미구현 상태 확인](evidence/1202-redis-single-node-ha-disabled-masked.png) | Redis7.1.0/cache.t3.micro/Available/샤드1·노드1, 다중AZ·자동장애조치 비활성화, 전송·저장암호화 활성화. Redis HA 완성으로 기록하지 않음. |
| 18 | [Blue/Green에서 동일 EFS 테스트 파일과 SHA256 확인](evidence/1202-efs-blue-green-sha256-masked.png) | 두 Deployment 실행 컨테이너가 같은37byte 문자열 파일을 읽고 동일 SHA256. S3/CloudFront는 후속 검증 이미지와 연결하며 동기화 예약 실행까지 의미하지 않음. |
| 19 | [EFS→S3 단발 검증 Job 완료와 정기 CronJob 중지 상태](evidence/1202-s3-oneoff-job-cron-suspended-masked.png) | smoke-s3-sync-role 인계, 지정 테스트 파일 upload, Job Complete1/1·23s, 기존 CronJob Suspend=True. CronJob 재개/자동실행 성공을 주장하지 않음. |
| 20 | [S3 직접 접근 차단과 CloudFront 콘텐츠 동일성 확인](evidence/1202-s3-private-cloudfront-sha256-masked.png) | S3 직접HTTP403·CloudFrontHTTP200, 37byte 테스트 문자열과 EFS 동일 SHA256. 이 단일 객체에 대한 경로/무결성 검증. |
| 21 | [S3 테스트 객체 삭제 후 올바른 리전으로 목록 재조회](evidence/1202-storage-test-object-cleanup-masked.png) | 객체 삭제 후 초기 KeyCount None과 명시 리전·no-paginate 재조회 KeyCount0 모두 보존. CloudFront 캐시 무효화나 모든 데이터 정리를 뜻하지 않음. |

### 진행률과 다음 작업

현재 HTTPS443 실제 전환·복귀 공동 근거는 예약 [PR #68](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/68)에서 AWS2에 등록됐다. 이번에는 연결 근거를 상세 보완한다. 기존 규칙상 **AWS1/2/3/4 각2점 =8/8(100%)**이며, DAY4의7/8 대비 DAY5 AWS2만1점 증가이며 이번 후속 보완으로 점수를 중복 가산하지 않는다. [근거 감사](../docs/progress/1202-aws-evidence-audit.md)와 [공식 집계](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)를 확인한다. 이 대표4개 이정표가 전체 NFR·장기운영·모든 장애 검증100%를 뜻하지 않는다. 다른 팀원 점수·산식은 변경하지 않는다.

1. Scheduler 자동 실행의 CloudWatch/Slack 시각과 v3 제공 코드와 실제 배포본 대조, 지원 요금 처리 결과를 확인한다.
2. NFR-05의 첨부 다운로드 동시부하·캐시 우회 경로,2000VU응답미수신 원인을 분리해 후속 시험을 합의한다. 이번 게시 중 추가부하는 실행하지 않는다.
3. 개인 임시IAM회수/역할권한축소, 최종 운영values/RBAC, 배포설정 영속화와 guard강제종료 복원을 인계한다.
4. S3정기동기화 재개 여부·RedisHA 및 백업보존 정책은 공용 설계·비용과 함께 합의한다. 임의 변경하지 않는다.

인계는 기존 [#11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11), [#45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45), [#56](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/56)에 이어 기록한다. 현재 대화 검색17:15·첨부목록17:05KST까지의 접근 범위를 명시하며, 이미 확보한 자료를 다시 요청하지 않는다.

---

## 2026-12-02 — DAY 5 예약 게시 이력 (PR #68)

17:27:33 KST에 병합된 최초 예약 게시의 당시 수집 범위를 보존한다. DB 한도 화면·코드·이미지·Budgets 등 후속 확보 결과는 위 상세 보완을 따른다. 이 기록을 별도 신규 실적으로 중복 계산하지 않는다.

[상세 운영 기록](operations/1202-load-cost-and-https.md) · [CloudWatch 실제 수치 발췌](verification/1202-cloudwatch-metrics.log) · [출처·캡처 색인](verification/1202-source-index.md).

- AWS HTTPS 443 실제 신규 전환·합성 실패 후 자동 복귀는 CI/CD 팀과 공동 검증했다. 기존 rollback 270/270, guard rollback 274/274, 신규 switch 154/154. 세 CSV의 698/698 HTTP200/PASS를 직접 대조했다. 22.52/25.02초, 23.38/25.09초, 신규 23.55초. [팀 로그](../cicd/verification/1202-final-release.md).
- AWS 지표는 초기 1,000 VU의 RDS 연결 최대37, Target5XX 4,618, P95 1.322초를 확인. DB 연결 한도30은 사용자/팀 보고로 구분. 서버 PR #63 및 CI/CD 재배포 후 최종 1,000 VU 503=0, P95 200.73ms, 1,500 VU 60초 PASS, 2,000 VU 12초 FAIL(636 status0). CPU 500m 복원, 양 슬롯 DB_POOL_MAX=4. [팀 결과](../cicd/verification/1202-performance-final.md).
- 별도 EFS/S3/CloudFront 시험 파일 해시 일치, 직접403/CDN200. 이전 이관 실적과 구분. Slack 비용 리포트 12:06 수신 화면 확인; 수동/예약 호출 식별 미확인. 원문 비용 CLI 발췌에서 Business Support+ 0.968426 USD, 크레딧/환불 제외 기준 확인.
- 막힌 부분: DB 오류 전문·CPU 정확한 시험 delta·k6 원시 JSON·Lambda 코드/예약 invocation·최종 IaC 및 임시 권한 회수 미확인. 당일 VPN 제외 발표 범위만 적용, 공식 팀 기준 변경 없음.
- 다음: 강찬영과 후보 env 지속성·guard 복구, 이준호와 DB/Redis pool 지표·문의 알림, AWS 비용 예약/청구 및 권한·S3 동기화 정리. 추가 부하 시험 종료.
- 증빙: 새 AWS 이미지 0장, 기존 팀 마스킹 캡처 재사용; 실제 ZIP 화면 8개를 확인하고 색인에 파일명과 증명 범위를 기록. 이번 게시 자체는 AWS 인프라 재실행이 아니다.

## 2026-12-01 — DAY 4 AWS HTTPS·워커 교체·Descheduler

### 실제 AWS 작업과 이번 문서 보완

작업일은 **2026-12-01 KST**다. 프로젝트 당일 사용자 대화와 실제 첨부 텍스트 9개·캡처를 대조했다. 예약 작업 [PR #53](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/53)(17:19 KST)·[PR #54](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/54)(17:22 KST)의 기존 결과에 실제 마스킹 캡처 14장, Blue 시험 values 전문과 상세 명령·오류 경과를 통합한다. 당시 이미지 미게시 제한은 이번 원본 확보로 해소했다. 이번 게시 작업 자체는 AWS 인프라 구축·명령 재실행이 아니다.

[전체 경과](operations/1201-https-worker-descheduler.md) · [HTTPS·접근 권한](infrastructure/1201-https-and-rbac.md) · [워커·Descheduler 실제 순서](operations/1201-worker-and-descheduler.md) · [출처·시각·수집 범위](verification/1201-source-index.md).

### 목적·기술·환경과 확인 결과

공개 Notice의 TLS 경로, 워커 교체 중 서비스 관찰, 새 AZ의 앱 재분산을 확인했다. DNS/ACM/ALB는 HTTPS 진입점을, ASG/EKS는 워커 용량 복구를, Descheduler와 PDB는 제한된 자발적 eviction으로 앱 재분산을 담당한다. [공용 아키텍처](../docs/architecture/README.md)와 [IP·통신 설계](../docs/architecture/ip-plan.md)를 따르며 임의 인프라·버전 변경은 하지 않았다.

실제 사용자 실행 위치는 관리 EC2의 `ec2-user`, 리전 `ap-northeast-2`, 워커 AZ `2a/2c`, kubelet `v1.37.1-eks-9adbfea`, 앱 namespace `notice`, Descheduler chart/image `0.37.0`다. 같은 자료에 없는 다른 도구 버전은 추정하지 않는다. Jenkins `ubuntu`의 조사와 팀원 `ansadmin`/Jenkins VERIFY는 실행 주체를 분리했다.

| 작업 | 실제 확인 결과 | 근거·한계 |
| --- | --- | --- |
| DNS·TLS | Cloudflare 부모/Route 53 하위 위임, ACM 발급; HTTP 301 → HTTPS 200, OpenSSL 0 | [상세](infrastructure/1201-https-and-rbac.md). 설정 입력 화면만으로 저장 성공을 확정하지 않음 |
| 워커 교체 | START_TIME 12:38:32 → 신규 Ready 12:39:10(38초) → 기존 목록 제외 12:40:07(95초), 후속 2AZ Ready·ASG Healthy 2 | 사전 drain, 대상 앱 Pod 없음. 시작 마커와 5초 조회 관측값이며 정확한 API 수락·EC2 종료·서비스 RTO가 아님 |
| 요청 표본 | 12:37:20~12:39:57 `/health` 147 + `/notices` 147, 모두 200 | [기존 원문 CSV](verification/1201-worker-https.csv). 기존 NotReady 12:39:44 이후 26건도 200, 목록 제외 10초 전에 종료 |
| PDB·재분산 | PDB 각 minAvailable 1. Green 14:37:32·Blue 14:45:45 실제 eviction 각 1개/API 201·Job Complete | [실제 로그](verification/1201-descheduler-excerpts.log). 중간 1/2를 보존하고 후속 2/2·슬롯별 2AZ 화면으로 갱신 |
| 예약 운영 | Forbid, 5분, Asia/Seoul, suspend False, dry-run False; 조회된 성공 Job 06:00·06:05·06:15 UTC 각 0 eviction | 모든 5분 구간이나 워커 장애부터 예약 재분산까지 한 번에 검증한 것은 아님 |
| 권한 인계 | 17:00:35 그룹 impersonation 7/7·3/3, IAM 443 allowed/80 implicitDeny·지역 context 누락 | 실제 Ansible 주체의 재검증·실제 listener 변경과 구분 |
| 팀 CI/CD | 15:26 Ansible·15:42 Jenkins HTTPS VERIFY 성공, 각 슬롯 Ready 2/Healthy 2 | [팀원 직접 기록](../cicd/verification/1201-https-handoff.md). 우빈 개인 CI 구현 실적·실제 신규 전환/롤백으로 쓰지 않음 |

### 원문 코드·명령과 오류 경과

[노드 로그](verification/1201-worker-nodes.log)에 측정 전 Pod 목록·실제 curl 루프·노드 조회·집계·교체 직후 한 AZ 편중을 연결했다. [Descheduler 로그](verification/1201-descheduler-excerpts.log)는 초기 dry-run 0, protection 변경 후에도 0, Green/Blue 실제 퇴거, event broadcaster 경고, dry-run/suspend 복원 순서를 보존한다. [Green](infrastructure/1201-descheduler-green-test-values.yaml.example)·[Blue](infrastructure/1201-descheduler-blue-test-values.yaml.example) 시험 values는 `cat` 전문 각 53행이며 원래 구성 유지, [PDB](infrastructure/1201-notice-pdb.yaml)는 실제 캡처의 전체 전사다. 최종 운영 values·완전한 RBAC·Terraform 소스는 만들지 않았다.

오전 로컬 POST 500은 의도한 결함 주입의 검출 성공이다. DescribeListeners의 ARN 누락, 기존 Green Pod 종료 Error와 대체 Pod Ready, Metrics API 조회 불가, drain 서버 dry-run의 emptyDir 차단을 각각 남겼다. 11:01:34 사용자 메시지에서 `--delete-emptydir-data` 후 실제 drain·SchedulingDisabled·재배치 결과를 회수했으나 전체 성공 로그는 없다. emptyDir 차단을 EFS 자격증명 오류로 바꾸지 않는다. [오전 원문 조사](verification/1201-morning-inspection.log)와 [상세 오류표](operations/1201-worker-and-descheduler.md)를 참고한다.

### 실제 캡처 14장 — 번호·목적·확인점

관리 IP·계정·리소스 식별자·세션 쿠키를 불투명하게 제거한 실제 사본이다. 업로드 시각·원본 이름은 [색인](verification/1201-source-index.md)에 분리했다. 이전 AWS 28장을 보존하며 신규 14장을 추가한다.

| 번호 | 실제 화면 | 확인점·증명 범위 |
| --- | --- | --- |
| 1 | [ACM 인증서 발급됨, RSA 2048](evidence/1201-acm-issued-masked.png) | 갱신 화면 2026-12-01 11:55:13 KST. 당시 사용 중 아니요. 이 화면만으로 ALB 연결은 입증하지 않음. |
| 2 | [HTTP 301 → HTTPS 200, OpenSSL 호스트명 및 인증서 검증 성공](evidence/1201-alb-https-redirect-tls-masked.png) | 2026-12-01 03:15:54–03:16:07 UTC HTTP 헤더. Verify return code: 0 (ok). 단일 시점 결과. |
| 3 | [ASG Unhealthy 교체 요청 수락](evidence/1201-asg-replacement-request-masked.png) | START_TIME 2026-12-01T03:38:32Z. 사전 cordon 후 Unhealthy를 지정한 통제 실험이며 자연 장애가 아님. |
| 4 | [교체 신규 노드 NotReady → Ready 시각](evidence/1201-worker-new-node-ready-masked.png) | 03:38:59/03:39:05 NotReady, 03:39:10Z Ready. 명령 직전 START_TIME 03:38:32Z와 비교하면 38초. 기존 노드 행도 보존. |
| 5 | [교체 후 노드 2 Ready, Blue/Green 2/2, HTTPS 엔드포인트 200](evidence/1201-worker-final-ready-https-masked.png) | 03:47:04Z 두 경로 헤더. 쿠키와 실제 관리 주소를 제거. |
| 6 | [ASG Desired 2, 2a/2c 각각 InService/Healthy](evidence/1201-asg-two-healthy-masked.png) | 화면 내 자체 시각이 없어 95초 계산의 단독 근거로 사용하지 않음. |
| 7 | [PDB 두 개 원문 YAML, server dry-run, 실제 생성 및 조회](evidence/1201-pdb-created-masked.png) | 각 슬롯 minAvailable 1, allowedDisruptions 1. Descheduler 설치 증거는 이 화면에 없음. |
| 8 | [성공 예약 Job 세 개에서 totalEvicted=0/evictionRequests=0](evidence/1201-descheduler-three-runs-masked.png) | 06:00, 06:05, 06:15 UTC 로그. 연속 세 번 5분 간격 실행으로 표현하지 않음. |
| 9 | [슬롯별 두 AZ 분산, Blue/Green 각 2/2, PDB와 HTTPS 200](evidence/1201-final-topology-pdb-https-masked.png) | 각 슬롯 두 Pod의 ZONE/READY, PDB minAvailable 1/allowedDisruptions 1. 운영 전체 기간 무중단 의미는 아님. |
| 10 | [Descheduler CronJob 운영 설정 조회](evidence/1201-descheduler-schedule-masked.png) | Forbid, --dry-run=false, */5 * * * *, Asia/Seoul, suspend False, ACTIVE 0. |
| 11 | [Blue/Green 대상 그룹 각각 target 두 개 healthy](evidence/1201-final-target-groups-healthy-masked.png) | 실제 Target IP를 마스킹. 조회 시점의 상태이며 장기 가용성은 보장하지 않음. |
| 12 | [Green/Blue 분산 복구 테스트에서 실제 Pod 퇴거 각 1개](evidence/1201-descheduler-blue-green-evictions-masked.png) | Green 05:37:32Z, Blue 05:45:45Z, RemovePodsViolatingTopologySpreadConstraint, totalEvicted=1. 예약 정상 실행 무퇴거 결과와 구분. |
| 13 | [drain server dry-run이 EFS CSI emptyDir 때문에 차단됨](evidence/1201-drain-dry-run-blocked-masked.png) | 실제 drain 성공이 아님. --delete-emptydir-data가 필요하다는 오류만 관찰. 명령은 --dry-run=server. |
| 14 | [로컬 결함 주입 HTTP 500을 검사기가 감지](evidence/1201-local-fault-injection-detected-masked.png) | 루프백 테스트의 CHECKER_EXIT_CODE=1, EXPECTED FAILURE DETECTED. 실제 운영 서비스 장애 또는 배포 실패로 일반화하지 않음. |

![2. HTTP 301·HTTPS 200와 TLS 검증](evidence/1201-alb-https-redirect-tls-masked.png)

![9. 최종 슬롯별 두 AZ 분산과 PDB·HTTPS](evidence/1201-final-topology-pdb-https-masked.png)

### 진행률·미완료·다음 작업

공식 AWS는 **7/8(87.5%)**, AWS1=2·AWS2=1·AWS3=2·AWS4=2다. AWS4 실행 근거는 PR53/54에서 이미 등록했으며 이번 추가 캡처로 중복 가산하지 않는다. 현재 443 전환·복귀 실행 전인 AWS2는 1점 유지. [DAY4 판정과 근거](../docs/progress/1201-aws-evidence-audit.md).

실제 Ansible 역할 권한·IAM 지역 context 재검사 → CI/CD 공유 lock·suspend 상태 복원 → HTTPS 443 실제 전환/자동 복귀 순서로 인계한다. 최종 운영 values/RBAC 전문, Metrics API, 개인 임시 권한 회수, 비용 조건 대조·수신, FILE_BASE_URL·Redis 운영 전환도 남아 있다. 이미 확보한 CSV·시험 values·14장 캡처를 사용자에게 다시 요청하지 않는다. [기존 인계 Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11) · [알림 설계 Issue #45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45).

---

## 2026-11-30 — DAY 3 AWS 실제 작업 및 근거 보완

### 이번 기록과 실제 AWS 작업의 구분

작업일은 **2026-11-30 KST**다. 프로젝트 대화와 실제 첨부 원본, 최신 main의 팀원 결과를 수집·대조했다. 이번 GitHub 정리 중 AWS 인프라 변경·명령 재실행은 하지 않았다. 최초 자동 정리는 [PR #48](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/48)로 17:28 KST 병합됐으며, 당시 새 이미지0장이었던 기록에 실제 마스킹 캡처9장과 후속 근거를 보완한다.

검색은 「20261130 3일차」, 「CloudWatch 경보 테스트」, 「IAM 사용자 생성 요청」 등 당일 프로젝트 대화와 관련 후속 결과를 대상으로 했다. Personal Context 반환은 선별·축약된 결과가 포함되어 모든 메시지 전문을 열람한 것으로 보장하지 않는다. 원본 첨부의 최신 확인 범위는 **17:14:45 KST 업로드**까지이고, 게시 자료 대조 기준 main은 `32f5766`이다. 메시지 시각·원본 업로드 시각·화면 내부 이벤트 시각을 분리했다. [원본·시각·증거 수준 색인](verification/1130-day3-evidence.md).

### 목적·환경·기술 선정과 전체 구성

EFS의 신규 첨부를 S3로 동기화하고 CloudFront/OAC 경로의 접근 통제·해시를 검증했다. RDS PITR과 S3 Versioning은 데이터 복구 경로를 시험하고, CloudWatch·SNS·Amazon Q·Slack은 운영 관찰과 알림 전달을 연결한다. Budgets와 Cost Explorer는 예산 조건과 실제 표시 비용을 대조하기 위해 사용했다. 이 선택 목적을 성능 개선·비용 절감 실측으로 바꾸지 않는다.

[공용 아키텍처](../docs/architecture/README.md)와 [IP·통신 설계](../docs/architecture/ip-plan.md)를 재사용한다. CloudFront HTTPS와 ALB HTTPS, 현재 Slack 경로와 공용 SNS→SQS→메일 설계, 단일 노드 Redis와 고가용성 목표의 차이는 각 담당 기록과 Issue #11/#45에서 추적한다.

| 환경·주체 | 확인한 값·범위 | 상세 기록 |
| --- | --- | --- |
| EKS·워커 | ap-northeast-2a/c, v1.37.1-eks-9adbfea, 노드2 Ready; Blue/Green각2/2, Pod4 Running·재시작0 | [기반·접근](infrastructure/1130-cloudfront-and-access.md) |
| RDS | MariaDB10.11.19, db.t3.micro, gp3 20GiB, 암호화·private·SingleAZ. 복원 DB TLS_AES_256_GCM_SHA384 | [복구 순서](migration/1130-sync-cloudfront-recovery.md) |
| Redis | OSS7.1.0, cache.t3.micro, primary1, TLS required·저장 암호화, MultiAZ/자동 failover 꺼짐 | [인프라·권한 인계](infrastructure/1130-cloudfront-and-access.md) |
| 실행 위치·권한 | Terraform EC2의 ec2-user, SNS 시험은 CloudShell, Ansible 제한 권한 검사는 ansadmin의 인스턴스 역할 | 각 상세 문서의 주체·시각별 결과. 개인 IAM 권한과 혼합하지 않음 |
| 도구 원문 | kubectl·AWS CLI·mariadb·curl·sha256sum·jq의 실제 화면 발췌 | 각 CLI 버전과 Terraform/YAML/JSON 원문 전문은 미확보. 실행 파일처럼 재구성하지 않음 |

### 실제 순서와 확인 결과

1. **업무 앱·기존 첨부 재검증:** Green health/version/notices200·DB/storage UP와 기존 첨부189525bytes·SHA 일치. 잘못 지정한 다운로드 ID의404 후 게시글17의 실제 다운로드 링크에서 file8을 찾아200을 확인했다. DAY2 이관을 당일 새 이관으로 중복 기록하지 않는다.
2. **예약 동기화:** 첫32byte 시험 파일의 두 Pod 공유와 S3 반영을 확인하고, 별도 신규 파일에서24초 관측·해시 일치 및 두 예약 Job Complete1/1을 확인했다. 최종 CronJob은 suspend=True·active0다. [실제 명령·파일 해시](migration/1130-sync-cloudfront-recovery.md).
3. **CloudFront/OAC:** 초기 InProgress 뒤 최신 Deployed, sigv4/always, S3 직접403·CF200·해시 일치, Miss→Hit→Hit. 서비스 ALB HTTPS와 FILE_BASE_URL 운영 적용은 별도다. [검증 과정](infrastructure/1130-cloudfront-and-access.md).
4. **RDS·S3 복구:** PITR 시험 DB가 Available로 관측될 때까지12분35초, 초기 앱 계정 ERROR1045 뒤 관리 계정 TLS 접속, 복원 DB15/2/6·digest 확인. 두 DB 조회는 모두 복원 DB이며 운영 원본 전체 대조가 아니다. S3 시험 객체의 삭제 마커 제거·SHA/cmp PASS와 시험 버전 정리를 확인했다. [오류·조치·검증 범위](migration/1130-sync-cloudfront-recovery.md).
5. **운영 관찰·알림:** 경보7개·대시보드11위젯·ASG Healthy2. 15:04 강제 ALARM/OK의 SNS action 성공과 팀원 Slack 실제 수신을 연결했다. ASG 빈 변수 오류와 최초 SNS 미연결 상태는 과거 경과로 남겼다. [운영 기록](operations/1130-monitoring-and-budget.md).
6. **비용·권한 인계:** 월$20 예산3조건과 Cost Explorer11/25~30 표시$34.15를 확인했다. Budgets$0과 차이는 원인 미확인이다. Ansible 임시 exec 회수 후 제한된 권한 no를 확인했으며 개인 IAM 임시 정책·Terraform AdministratorAccess는 별도 후속이다.

### 팀원 실적과 진행률

강찬영의 [실제 JSP 전환·복귀](../cicd/verification/1130-jsp-live-rollback.md), [전체 자동 연쇄](../cicd/verification/1130-full-cicd-auto-release.md), [Redis 후보 검증](../cicd/verification/1130-redis-live-candidate.md)을 연결한다. Redis OFF/ON 각8/8, ON100/100 HIT, 격리 FALLBACK4/4·별도 정상 HIT4/4는 팀원 실행 결과다. Blue 운영 유지·Green ON 후보 상태이며 전체 Redis 장애·운영 전환·정식 OFF/ON 성능 개선율은 아니다. 이준호의 [SNS/Amazon Q·Slack 수신](../server/verification/1130-slack-alert-check.md)도 개인 실적으로 합치지 않는다.

PR #48과 main 자동 집계에서 **AWS1=2/AWS2=1/AWS3=2/AWS4=1, 합계6/8(75%)**를 확인했다. 이 보완은 같은 점수를 유지하며 실제 이미지와 판정 근거를 연결한다. AWS4의 모니터링 부분 구현만 등록하고 워커 장애·교체 검증 점수는 등록하지 않는다. [진행률 감사](../docs/progress/1130-aws-evidence-audit.md).

### 실제 원본 캡처9장과 증명 범위

원본을 확인하고 계정·관리주소·리소스 식별자를 불투명하게 제거했다. 마스크 밖 픽셀 동일성과 부가 메타데이터 제거를 확인했다. 아래 시각은 **원본 업로드 시각(KST)**이며 캡처·실행 시각으로 대신 쓰지 않는다. 기존 AWS19장을 보존하여 AWS 증빙은 총28장이다.

#### 1. 경보 7개 OK — 17:14:45 업로드

![1. 경보 7개 OK](evidence/1130-cloudwatch-seven-alarms-masked.png)

최신 저장된 경보 상태를 확인한다. 실제 장애 유발이나 모든 임계치 시험 완료를 증명하지 않는다. 원본: `image(20261130-081447).png`.

#### 2. ASG 정상 용량 — 17:14:32 업로드

![2. ASG 정상 용량](evidence/1130-asg-two-healthy-instances-masked.png)

Min2/Max3/Desired2와 인스턴스2개 InService·Healthy를 보여 준다. 장애 뒤 교체 과정은 별도다. 원본: `image(20261130-081433).png`.

#### 3. CloudWatch 대시보드 — 12:21:01 업로드

![3. CloudWatch 대시보드](evidence/1130-cloudwatch-dashboard-masked.png)

11위젯과 경보·용량·RDS 지표를 보여 준다. 5xx의 데이터 없음 표시를 0건으로 바꾸지 않는다. 원본: `image(20261130-032102).png`.

#### 4. 비공개 S3와 CloudFront 배포 경로 — 11:01:38 업로드

![4. 비공개 S3와 CloudFront 배포 경로](evidence/1130-cloudfront-s3-access-and-hash-masked.png)

S3 직접403, CloudFront HTTPS200·189525bytes·해시 일치를 확인한다. ALB HTTPS 완료와 구분한다. 원본: `image(20261130-020139).png`.

#### 5. 신규 파일 예약 동기화 — 10:32:29 업로드

![5. 신규 파일 예약 동기화](evidence/1130-s3-scheduled-sync-masked.png)

24초 관측·SHA 일치와 시험 뒤 CronJob 정지를 함께 보여 준다. 상시 운영 재개를 증명하지 않는다. 원본: `image(20261130-013230).png`.

#### 6. 월 예산 알림 조건 — 16:13:11 업로드

![6. 월 예산 알림 조건](evidence/1130-budget-alert-thresholds-masked.png)

실제 >$16, 예상 >$20, 실제 >$20의 저장된 조건을 보여 준다. 비용 경보 실제 수신은 별도다. 원본: `image(20261130-071312).png`.

#### 7. 실제 비용 보고서 — 16:33:28 업로드

![7. 실제 비용 보고서](evidence/1130-cost-explorer-usage-masked.png)

11/25~30 표시 총 $34.15·일평균 $5.69·16서비스를 확인한다. 적용 필터1개 종류·선택값과 최종 청구액은 미확인이다. 원본: `image(20261130-073328).png`.

#### 8. RDS PITR Available 관측 — 13:39:25 업로드

![8. RDS PITR Available 관측](evidence/1130-rds-restore-duration-masked.png)

12:42:28~12:55:03 KST의 12분35초를 확인한다. 복원 요청 제출 시각 또는 전체 서비스 RTO와 구분한다. 원본: `image(20261130-043926).png`.

#### 9. S3 버전 복구 무결성 — 13:57:27 업로드

![9. S3 버전 복구 무결성](evidence/1130-s3-version-recovery-masked.png)

삭제 마커 제거 뒤 SHA 일치·cmp 성공을 확인한다. 전체 버킷 복구나 복구 시간 시험은 아니다. 원본: `image(20261130-045728).png`.

이미 존재하는 [Redis 구성 화면](../cicd/evidence/2026-11-30/redis/1130-01-elasticache-masked.png)과 [Slack ALARM·OK 수신 화면](../server/evidence/2026-11-30/1130-08-slack-cloudwatch-alarm-ok-masked.png)은 원격 원본을 확인한 뒤 연결하며 중복 저장하지 않았다.

### 남은 문제·다음 작업

- **이우빈·강찬영:** ALB 도메인/ACM/HTTPS, FILE_BASE_URL과 Redis 운영 전환 여부, 시험 데이터 정리·CronJob 재개를 합의한다. 현재 정지/후보 상태를 임의 변경하지 않는다.
- **이우빈·강찬영:** 실제 워커 중단 중 요청 실패·회복과 ASG 대체 준비 시간, PDB 필요성을 같은 시험으로 확인한다.
- **이우빈·이준호:** 비용 기준 불일치와 Budgets 실제 수신을 확인하고, Slack 통합과 공용 알림 설계 차이를 [Issue #45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45)에 인계한다.
- **이우빈:** 개인 IAM 임시 EKS Secret 정책 회수, Terraform 역할 AdministratorAccess 축소, 저장된 ASG 경보 세부 조건과 Blue 비교/평가 조건 후속 재조회를 확인한다. [Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11).
- **미확보 원문:** 실제 Terraform, CronJob/ServiceAccount·IAM/RBAC 설정 전문, dashboard.json·경보 변경 JSON, CI/CD 로컬 CSV. 이미 회수한 이미지·명령·해시는 다시 요청하지 않는다. PC·EC2에만 있는 원문을 수집했다고 주장하지 않는다.

---

## 2026-11-28 — DAY 2 기록 재게시와 진행률 근거 보완

오늘 수행한 작업은 **11/27 자료 회수·원본 대조·마스킹·문서화·GitHub 반영**이다. AWS·EC2·Kubernetes에서 새 구축이나 시험을 실행한 것이 아니다. 작업 날짜를 11/28의 새 AWS 실적으로 바꾸지 않았다.

1차 점검에서는 대화 검색 오류가 있었고 PR #27에 콘솔 원본 9장을 보완했다. 이 PR은 11/28 19:47:40 KST에 main에 병합됐다. 이후 이번 재조회에서는 실제 대화 검색이 응답했고, EKS 노드 AZ·RDS 복원 명령·EFS/S3 해시·당일 마지막 후속 결과를 추가 회수했다. 실제 인계 압축파일 내부의 집계·해시·JPG 바이트와 대조했고, 원본 schema.sql은 공용 app/sql/schema.sql과 바이트가 같음을 확인했다.

진행률은 첨부 지침과 저장소의 기존 기준인 **구현 또는 부분 구현 1점 + 완료 조건에 맞는 실행 근거 1점**으로 다시 등록한다. 1차 점검에서 부분 구현도 전체 완료처럼 엄격하게 판단한 부분을 정정한다. 공통 계산 코드는 바꾸지 않으며 다른 팀원의 evidence 기록을 보존한다. [원인·1차 이력·후속 정정](operations/1128-progress-review.md)에 상세 근거를 남겼다.

기존 11/27 캡처 9장은 재사용하고, 저장된 ALB·RDS·EFS 보안 그룹 규칙 화면 **3장**만 추가로 마스킹했다. 기존 11/26 캡처 7장을 포함해 AWS 증빙 이미지는 총 19장이다. 실제 원본과 공개본의 마스크 밖 픽셀을 대조했고 PNG 부가 메타데이터를 제거했다.

작업 중 main에 추가된 서버 DAY2 PR #30도 확인했다. 최신 main의 팀원 파일·증빙과 자동 갱신 README를 보존하는 기준으로 동기화한다. 이번 수정은 AWS 담당 자료와 관련 공용 일지·증빙 색인·이관 결과 행에 한정한다.

---

## 2026-11-27 — DAY 2 AWS 상세 (11/28 재조회 보완)

### 목적·사용 기술·전체 시스템에서의 역할

EKS 기반을 CI/CD에 인계하고, ALB의 두 대상 그룹을 연결하며, 온프레미스 데이터를 RDS·EFS·S3로 옮긴 결과를 확인했다. EKS는 앱 실행 기반, Access Entry/RBAC는 배포 주체의 접근 통제, ALB는 슬롯별 트래픽 연결, RDS는 DB 대상, EFS는 공유 첨부, S3는 객체 보관·후속 배포 경로다. 선택한 기술의 목적과 실제 성능·비용·장애 복구 실측은 구분한다.

[공용 아키텍처](../docs/architecture/README.md)와 [IP·통신 허용표](../docs/architecture/ip-plan.md)를 설계 기준으로 재사용한다. 현재 자료와 다른 HTTPS·SG 출발지·버전·FILE_BASE_URL 상태는 [인계·차이점](operations/1127-sync-and-handoff.md)에 기록했고 인프라를 임의로 바꾸지 않았다.

### 환경·권한·확인된 버전

| 항목 | 실제 확인 내용 | 출처·제한 |
| --- | --- | --- |
| AWS 위치 | ap-northeast-2, 노드 AZ 2a·2c | 09:17:41 사용자 출력 |
| AWS 명령 실행 주체 | Terraform EC2 / ec2-user | 노드 조회·RDS 복원·EFS 전송·S3 해시의 회수 문맥. 실제 주소 비공개 |
| DB/첨부 작업 위치 | ~/smoke-db/handoff-20261127-1404 | 16:19:48·16:25:58·16:35:22 사용자 문맥 |
| EKS | 제어 영역 1.37 ACTIVE, private API | 팀 오전 DescribeCluster 로그. 워커 OS AL2023·amd64는 11/26 확인 이력 |
| Helm / LBC | Helm v4.3.2, chart 3.6.2, STATUS deployed | 11:05:34 사용자. Controller 이미지/App version 미확인 |
| DB | 원본 10.11.19-MariaDB / RDS 10.11.19-MariaDB-log | 실제 인계 파일 / 16:19:48 사용자 |
| 파일 경로·권한 | /var/smoke/attach, UID:GID1500:1500, 실제 첨부 -rw-r----- | 16:25:58 두 AZ 결과 |
| Ansible·앱 인계 | ansadmin, kubectl1.37.3, Ansible2.16.3·Python3.12.3; 최종 앱 Java17·Tomcat10.1 | [팀 오전 로그](../cicd/verification/1127-day2-midpoint.md), [DAY2 회의록](../docs/daily/1127-meeting.md). 팀원의 구현 실적과 구분 |

### 시간순 실제 수행·검증

아래 시각은 **원래 사용자 메시지 KST**이며 캡처 업로드 시각과 구분한다. 명령·출력의 회수 범위와 생략 여부는 [검증 로그](verification/1127-recovered-user-results.log)에 적었다.

| 시각 KST | 작업과 확인 결과 | 상세 근거 |
| --- | --- | --- |
| 09:17:41 | 노드 2개 Ready, 각각 2a·2c; Pod6 Running·restart0. 접근 그룹 불일치 발견 | [EKS·접근 인계](infrastructure/1127-eks-access-and-controller.md) |
| 09:18:59 | Access Entry의 그룹이 RoleBinding과 일치하는 후속 출력 | 같은 문서. 수정 제안 명령을 실제 실행으로 쓰지 않음 |
| 11:05:34 | Helm 실제 설치 명령, chart3.6.2, STATUS deployed·revision1 | 같은 문서·사용자 로그. 이미지 태그 미확인 |
| 오전~점심 | ALB Blue/Green 대상 각각 Healthy2, HTTP80 Blue100/Green0, 정적 test-v2 응답 | 아래 실제 캡처와 [콘솔 구성](infrastructure/1127-console-configuration.md) |
| 15:16:14 | EFS PV5Gi/RWX/Retain·PVC Bound, 두 AZ 공유 쓰기 시험 | [이관 과정](migration/1127-source-and-target-evidence.md). 시험 파일 해시와 실제 첨부 해시는 별개 |
| 16:19:48 | RDS 복원·스키마 적용 각각 exit0; 14/1/6과 비교 digest | 같은 문서. 실제 원본의 다섯 값과 대조 |
| 16:25:58 | 실제 첨부 EFS 전송 exit0; 두 AZ189,525bytes·1500:1500·동일SHA | 같은 문서. 원래 tar/kubectl 명령 순서 보존 |
| 16:35:22 | S3 AES256·189,525bytes·image/jpeg, 다운로드 SHA 일치 | 같은 문서. 실제 인계 JPG 바이트와 재대조 |
| 17:08:11 | S3 PAB4개true·Versioning Enabled·익명 직접접근403 | [사용자 로그](verification/1127-recovered-user-results.log). ALB HTTPS와 구분 |
| 17:22:05 | 수동 S3 동기화 Job Complete1/1·24초; CronJob suspend=True·LAST SCHEDULE 없음 | [운영 기록](operations/1127-sync-and-handoff.md) |
| 17:23:21 | 후속 작업은 월요일에 하기로 한 사용자 결정 | 같은 문서. 11/30 계획으로 분리 |
| 17:27:40 | 사용자 후속: Blue/Green 각2Pod Running·PVC Bound/RWX, CronJob정지·수동Job완료 유지 | 전체 원문 아닌 회수 요약. 최종 앱 기능·rollout·TG 검증과 구분 |

### 실제 명령·파일과 구축 전후의 차이

- **접근·Controller:** 노드 AZ 조회와 Helm 설치 실제 명령을 [infrastructure](infrastructure/1127-eks-access-and-controller.md)에 보존했다. 초기 그룹 불일치→후속 그룹 일치, 초기 Helm 미설치→install deployed로 상태를 갱신했다.
- **DB 이관:** 실제 gzip/sed 변환→mysql 복원→schema 적용→비교 뷰 조회 순서를 [migration](migration/1127-source-and-target-evidence.md)와 [검증 발췌](verification/1127-recovered-user-results.log)에 기록했다. RDS 사용 가능 화면에서 나아가 실제 DB 결과와 원본 대조를 연결했다.
- **파일 이관:** 실제 tar→kubectl exec→두 Pod sha256sum 순서를 보존했다. S3는 확인된 명령 조각과 실제 결과만 기록하고 생략 옵션을 임의 완성하지 않았다.
- **실제 확보한 코드:** 첨부 schema.sql은 [공용 스키마](../app/sql/schema.sql)와 바이트가 같아 기존 파일을 연결했다. 원문 없는 Terraform·IAM/RBAC·PV/PVC·CronJob YAML을 새로 만들어 당시 실행 코드라고 올리지 않았다.
- **권한·실행 주체:** AWS 담당의 실행과 팀 Ansible/Jenkins 결과를 분리한다. 사용자 성공 한 건을 다른 역할·namespace 전체의 권한 완료로 해석하지 않는다.

### 원본·대상 무결성 대조

원본 인계는 14:04:54 KST 수집, 15:46:56 첨부된 자료다. 온프레미스 기준값과 회수한 RDS 결과의 notice14/file1/inquiry6, content_digest·file_digest가 모두 일치했다. EFS 두 AZ와 S3 다운로드의 실제 첨부 SHA-256도 원본 JPG 바이트·원본 DB/파일 해시 목록과 일치했다. 전체 64자리 값과 비교 범위는 [이관 대조표](migration/1127-source-and-target-evidence.md)에 있다.

이 대조는 실제 인계 원본과 11/27 사용자 실행 출력을 비교한 것이다. 오늘 새 RDS 질의나 S3 다운로드를 실행한 것으로 표현하지 않는다. 원본 DB 덤프·첨부 JPG 자체는 공개하지 않았다.

### 막힌 부분·해결·미완료

접근 그룹 불일치는 09:18:59 후속 출력으로 해소를 확인했다. Port Forward Forbidden과 PVC Forbidden은 팀 후속 성공 로그를 연결했다. RDS 덤프 필터 명령은 실제 회수했지만 에러 원문 없는 특정 오류 코드는 만들지 않았다.

HTTPS·CloudFront/OAC·실제 JSP 앱의 DB/첨부 통합·신규 파일 예약 동기화·워커 장애/복구·비용 시험은 여전히 남아 있다. 수동 동기화 성공을 정기 실행 성공으로, S3 익명403을 ALB HTTPS 성공으로, Pod Running을 전체 앱 인수 완료로 바꾸지 않는다.

### 실제 콘솔 원본 12장과 증명 범위

아래 원본은 모두 11/27 프로젝트 첨부에서 확보했다. 시각은 **업로드 시각(KST)**이며 원래 메시지 시각·캡처 시각으로 대신 쓰지 않는다. 원본과 공개본에서 마스크 밖 픽셀을 대조하고, 계정·관리 주소·리소스 식별자를 불투명하게 제거했다.

#### 1. Blue 대상 그룹 — 11:36:27 업로드

![1. Blue 대상 그룹의 Healthy 2개](evidence/1127-alb-blue-targets-masked.png)

목적은 Blue 대상 등록과 상태 확인이다. IP 타입·HTTP 8080·대상 2개 Healthy가 보인다. 이 한 장으로 HTTPS나 전체 서비스의 무중단을 증명하지 않는다. 원본: `image(20261127-023628).png`.

#### 2. Green 대상 그룹 — 11:36:41 업로드

![2. Green 대상 그룹의 Healthy 2개](evidence/1127-alb-green-targets-masked.png)

목적은 후보 대상 그룹의 상태 확인이다. IP 타입·HTTP 8080·대상 2개 Healthy가 보인다. 실제 업무 앱의 DB·첨부 연동과는 별도다. 원본: `image(20261127-023642).png`.

#### 3. ALB HTTP 시험 응답 — 11:38:47 업로드

![3. ALB를 통한 정적 test-v2 브라우저 응답](evidence/1127-alb-http-response-masked.png)

목적은 ALB 주소로 정적 시험 페이지가 응답하는지 확인하는 것이다. 화면은 test-v2 응답을 보여 준다. HTTP 상태 코드나 TLS 성공을 이 캡처에서 별도로 읽어낸 것으로 표현하지 않는다. 원본: `image(20261127-023848).png`.

#### 4. 실제 리스너 설정 — 11:45:07 업로드

![4. HTTP80 리스너 Blue100 Green0](evidence/1127-alb-http-listener-masked.png)

저장된 HTTP:80 리스너의 Blue 100 / Green 0 전달 설정을 확인한다. 전환·복귀 전 과정은 팀 로그를 함께 봐야 하며 HTTPS 리스너 화면이 아니다. 원본: `image(20261127-024508).png`.

#### 5. RDS DB subnet group — 12:29:46 업로드

![5. RDS DB subnet group의 두 AZ](evidence/1127-rds-subnet-group-masked.png)

DB subnet group의 ap-northeast-2a/c를 확인한다. EKS 워커의 두 AZ 배치를 대신 입증하지 않는다. 원본: `image(20261127-032947).png`.

#### 6. EFS Access Point — 14:59:25 업로드

![6. EFS Access Point 사용 가능과 UID GID1500](evidence/1127-efs-access-point-masked.png)

Access Point 1개 사용 가능 및 POSIX UID/GID 1500:1500을 확인한다. 표시된 경로가 잘려 전체 경로를 추정하지 않았고, 두 AZ mount target·실제 mount·파일 해시는 별도 근거가 필요하다. 원본: `image(20261127-055926).png`.

#### 7. RDS 인스턴스 — 15:19:00 업로드

![7. RDS MariaDB 사용 가능 및 프라이빗 연결](evidence/1127-rds-instance-masked.png)

MariaDB, db.t3.micro, AZ ap-northeast-2c, 사용 가능, 3306, 퍼블릭 액세스 아니요, 서브넷 2개를 확인한다. 엔진의 세부 버전과 DB 복원 이후 건수·해시를 보여 주는 화면은 아니다. 원본: `image(20261127-061901).png`.

#### 8. S3 버킷 — 16:34:52 업로드

![8. 서울 리전 S3 버킷 목록](evidence/1127-s3-bucket-masked.png)

서울 리전 버킷 1개와 화면의 생성 시각 16:29:43 KST를 확인한다. 생성 전 양식의 보안 설정 선택을 생성 후 적용 검증으로 바꾸지 않는다. 원본: `image(20261127-073453).png`.

#### 9. S3 객체 — 16:35:10 업로드

![9. S3 객체1개와 크기·수정 시각](evidence/1127-s3-object-masked.png)

202611/ 아래 JPG 1개, 185.1 KB, 수정 시각 16:33:23 KST를 확인한다. 실제 원본 인계 목록과 같은 저장 이름임을 비공개 원본끼리 대조했으며 공개본의 식별자는 가렸다. 이 캡처 자체가 S3 재다운로드 SHA-256 일치를 보여 주는 것은 아니다. 원본: `image(20261127-073511).png`.

#### 10. ALB 보안 그룹 — 11:14:36 업로드

![10. ALB의 저장된 HTTP80·HTTPS443 인바운드 규칙](evidence/1127-alb-security-group-masked.png)

목적은 저장된 서비스 포트 규칙을 남기는 것이다. HTTP/TCP80·HTTPS/TCP443 두 규칙이 보인다. 소스 열은 화면 밖이라 허용 주소 범위는 미확인이다. HTTPS 리스너·인증서·접속 성공의 증거는 아니다. 원본: `image(20261127-021437).png`.

#### 11. RDS 보안 그룹 — 12:32:13 업로드

![11. RDS의 저장된 TCP3306 인바운드 규칙](evidence/1127-rds-security-group-masked.png)

목적은 DB 접속 허용 경계를 확인하는 것이다. 원본 SG 이름·식별자를 대조해 TCP3306 출발지 두 개가 Bastion SG와 EKS cluster SG임을 확인했다. 공개 사본은 실제 식별자를 제거했다. 이 화면 자체는 데이터 복원 성공을 증명하지 않는다. 원본: `image(20261127-033214).png`.

#### 12. EFS 보안 그룹 — 12:45:53 업로드

![12. EFS의 저장된 NFS TCP2049 인바운드 규칙](evidence/1127-efs-security-group-masked.png)

목적은 EFS 접속 허용 경계를 확인하는 것이다. 원본의 소스 SG를 대조해 EKS cluster SG임을 확인했다. NFS/TCP2049 규칙 존재와 실제 파일 공유 시험을 분리한다. 공통 설계의 노드 SG와 실제 연결 관계는 인계에서 추가 대조한다. 원본: `image(20261127-034554).png`.

### 팀원 실행 기록과 기여 구분

- [팀 오전 검증](../cicd/verification/1127-day2-midpoint.md): Ansible 역할·private API·namespace 권한·Port Forward 후속 성공. Jenkins와 Ansible 구현은 강찬영의 기여다.
- [Release #5](../cicd/verification/1127-notice-release-build-5-rollback.log): 정적 슬롯별 Healthy2, 전환20.23초·복귀21.56초, 최종Blue100/Green0.
- [연속 조회 집계](../cicd/verification/1127-alb-continuity-summary.md): 341/341 PASS, 실패0. 정적 시험·합성 실패의 결과이며 원본 CSV는 아직 미확보다.
- [오후 팀 로그](../cicd/verification/1127-day2-afternoon.log): PVC BOUND RWX, Green dry-run, 17:24 격리 후보 패치. 사용자의17:27 후속 요약을 함께 보되 최종 업무 앱 통합 검증으로 확대하지 않는다.
- [ECR 조회 발췌](verification/1127-ecr-images-masked.log)는 팀 CI 이미지와 연결한 AWS 담당 조회 자료다. CI 전체 구현 실적으로 바꾸지 않는다.

### 출처·수집 범위

11/28 20:16 KST 자료 정리 기준으로 프로젝트 「261127 2일차」와 관련 후속 메시지를 실제 검색했다. 메시지의 한국 날짜를 기준으로 11/27 오전부터23:59까지 찾았고, 이 회수분의 마지막 사용자 결과는 **17:27:40**이다. 이후 검색 결과가 없다고 실제 작업이 없었다고 단정하지 않는다. 전날 「IAM 권한 준비」 내용은 아래 11/26 이력과 이미 연결된 기록으로 보존했다.

Personal Context는 선택된 명령·출력과 요약을 반환했고 일부는 잘렸다. 제목이 명시 반환된 결과, 원래 USER 시각, 직접 첨부 원본, 팀 저장소 로그를 [검증 파일](verification/1127-recovered-user-results.log)에 구분했다. 모든 대화·PC/EC2 파일을 열람했다고 보장하지 않는다. 다른 학원 실습·개인 프로젝트 결과와 어시스턴트 제안 코드는 제외했다.

### 다음 작업과 꼭 필요한 누락 자료

[운영 인계표](operations/1127-sync-and-handoff.md)의 순서로 실제 업무 앱 통합→신규 파일 예약 동기화→HTTPS/CloudFront→워커 장애·비용 검증을 진행한다. 실제 Terraform·IAM/RBAC·PV/PVC·ServiceAccount/CronJob 파일과 LBC 이미지 태그, 후속 시험 출력은 아직 필요하다. 이미 확보한 RDS 명령·대상 대조·EFS/S3 해시·스키마·캡처는 재요청하지 않는다.

### 11/27 17:25 당시 회수 기록 (이력 보존)

아래는 기존 PR #27의 기록이다. 당시 대화 회수 요약과 이번 직접 확보한 원본을 구분하기 위해 남긴다. “신규 캡처 0장”은 당시 상태이며, 1차 보완의 9장은 11/28에 뒤늦게 회수한 11/27 원본이며 이번에 보안 그룹 3장을 추가했다.

수집 기준 17:25 KST. 프로젝트 「261127 2일차」 검색 결과와 실제 첨부 ECR CLI 및 팀원 저장소 기록을 대조했다. 대화 전체 및 신규 이미지 원본은 미확보. 이번 작업은 문서화이며 AWS 환경을 변경하지 않았다.

- 10:18 KST 첨부 ECR 조회에서 10:10:43 KST 등록된 이미지 태그와 digest를 확인했다. [CLI 발췌](verification/1127-ecr-images-masked.log). 팀 CI Build #3와 일치하며 CI 구현 자체는 팀원 성과다.
- [팀 오전 검증](../cicd/verification/1127-day2-midpoint.md): Ansible 역할 DescribeCluster 및 private API 접근, kubectl 1.37.3, notice Deployment/Service 작업 권한, Pod 조회/로그 확인. kube-system Deployment 생성 및 Node list 제한. Port Forward 권한 부족 후 get/create pods/portforward 재검증 성공. Blue/Green 각각 2/2 Ready, 총 4 Pod Running, 재시작 0.
- [CD #4](../cicd/verification/1127-notice-cd-build-4-deploy.log): 정적 Green test-v4 갱신, Blue test-v2 유지. [Release #5](../cicd/verification/1127-notice-release-build-5-rollback.log): 각 대상 그룹 healthy 2개, 전환 확인 20.23초, 의도적 검사 실패 후 복귀 확인 21.56초, 최종 Blue 100/Green 0. AWS 담당의 ELBv2 권한 추가는 팀원 보고이며 정책 원본 미확보.
- [연속 조회](../cicd/verification/1127-alb-continuity-summary.md): 341/341 성공, 실패 0, Blue 301/Green 40. 정적 테스트와 합성 assertion 실패이며 실제 장애 복구·HTTPS·업무 앱 무중단 보장은 아님. CSV 원본 미확보.
- 14:46 사용자 인계 요구: MariaDB 10.11 boarddb, RWX PVC, /var/smoke/attach, UID/GID 1500, UPLOAD_DIR, FILE_BASE_URL. 16:19~16:35 검색 회수 요약: RDS 10.11.19 복원 후 공지 14/첨부 1/문의 6 및 비교 digest 일치, 두 AZ EFS 테스트 Pod에서 189525 bytes 파일 해시 일치, S3 AES256 및 다운로드 해시 일치. 17:08 검색 회수 요약: Public Access Block 네 설정 true, Versioning Enabled, 비인증 직접 접근 403. 원문 전체 미확보이므로 요약으로만 기록.
- [팀 이미지 검증](../cicd/verification/1127-production-image-1500.log): 로컬 볼륨/H2 검사 성공, 실제 RDS/EFS 사용 아님. 특정 PVC get Forbidden, Secret get no. 필요한 PVC 조회만 협의하고 Secret 값은 공개하지 않는다.
- 다음: 실제 업무 앱 RDS/EFS 연결, CloudFront/OAC 및 FILE_BASE_URL, HTTPS, 워커 장애/비용 검증. Terraform, IAM/RBAC, PV/PVC, ALB 설정 및 원문 CLI/CSV 확보. 기존 [Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11) 참조. 신규 캡처 0장, 기존 7장 보존. 전체 이정표 근거 부족으로 점수 등록 변경 없음.



---

## 2026-11-26 — AWS 기반 현황 정리와 EKS 실행 상태 확인

### 1. 작업 목적과 이번 기록의 범위

SMOKE 프로젝트의 AWS 서비스 기반을 준비하고, CI/CD 담당자가 Jenkins와 Ansible을 거쳐 EKS 배포를 연계할 수 있도록 현재 구성과 검증 범위를 정리했다. 이번 기록의 핵심은 기존 네트워크 기반의 완료 보고, EKS 생성 계획과 적용 후 상태, 노드·시스템 Pod의 실행 상태, Ansible 인계 결과를 서로 연결하는 것이다.

**노드 2대의 Ready 및 시스템 Pod 6개의 Running 상태는 확인된 범위다.** 앱 배포, ALB 전환·복귀, 데이터 이관, 워커 장애 복구까지 성공했다는 의미로 확대하지 않는다. 노드 2대가 실제로 서로 다른 AZ에 배치됐는지도 아직 별도 증빙이 필요하다.

이 문서의 Terraform 계획·적용 결과와 kubectl 관찰 내용은 「IAM 권한 준비」 대화에서 회수한 내용에 근거한 **관찰 요약**이다. 원본 터미널 로그 전체를 그대로 저장한 기록으로 취급하지 않는다. 별도로 확보한 AWS CLI 첨부 원문과 실제 콘솔 이미지 7장은 아래에서 각각 원문 발췌와 이미지 증빙으로 구분한다.

### 2. 증거의 종류와 판정 방식

| 구분 | 이번 기록에 해당하는 자료 | 판정 범위 |
| --- | --- | --- |
| 사용자 완료 보고 | VPC·NAT Gateway·서브넷·라우팅·DNS·보안 그룹·RDS DB 서브넷 그룹 현황 | 사용자가 완료했다고 보고한 상태. 콘솔 설정값이나 모든 통신 경로를 독립 검증한 것으로 표현하지 않음 |
| 사용자 실행 결과의 회수 요약 | Terraform plan/apply 후 결과, 노드·Pod 출력 | 회수된 항목과 수치만 기록. 생략된 원문이나 명령을 복원해 만들어 넣지 않음 |
| 실제 첨부 텍스트의 원문 발췌 | EKS 지원 버전 조회, NAT Gateway 상태 조회 | 실제 조회 결과의 범위만 기록. 지원 버전 조회를 클러스터 배포 성공으로 해석하지 않음 |
| 실제 콘솔 이미지의 보안 처리 사본 | VPC·서브넷·보안 그룹·SSH·아웃바운드·도메인 화면 7장 | 화면의 설정·상태를 확인. 설정 화면만으로 통신 성공을 판단하지 않으며 업로드 시각을 캡처 시각으로 사용하지 않음 |
| 저장소의 실제 팀원 로그 | Ansible 원격 점검, Jenkins #8 테스트 앱 결과 | 해당 로그의 실행 범위에 한해 팀원 수행 결과로 참조 |
| 공통 설계·인계 문서 | IP·통신 설계, CI/CD Ansible 인계 문서 | 합의된 목표와 연동 기준. 설계 존재만으로 구축·테스트 완료를 판정하지 않음 |

관련 관찰 요약은 [11월 26일 EKS 확인 기록](verification/1126-eks-observations.log)에 연결한다. 이 기록의 출처 표시를 유지하며, 요약을 원본 실행 로그로 오인하지 않도록 한다.

별도 첨부 원문에서 발췌한 조회 결과는 [AWS CLI 원문 발췌](verification/1126-aws-cli-masked.log)에 연결한다. 원문에서 민감정보를 제거한 발췌와 대화 회수 요약을 구별한다.

### 3. 전체 시스템에서의 역할과 기술 사용 목적

아래 내용은 프로젝트 설계에서 각 기술을 사용하는 목적이다. 실제 측정한 성능 개선이나 장애 복구 효과를 뜻하지 않는다.

| 기술·구성 | 설계에서의 목적 | 이번에 확인한 범위 |
| --- | --- | --- |
| VPC·서브넷·라우팅·보안 그룹 | 서비스와 관리 통신의 경계를 구성하고 필요한 경로를 허용 | 사용자 보고와 실제 이미지에서 두 AZ의 public/app/data 서브넷 6개, 라우팅 테이블 4개, SG 목록 및 Jenkins SG를 소스로 하는 Ansible SSH/TCP 22 규칙 확인 |
| NAT Gateway | 프라이빗 계층의 외부 패키지·API 접근 경로 마련 | 실제 CLI 조회 결과에서 NAT Gateway 1개가 `available`. VPC 맵의 네트워크 연결 2개는 IGW 1개와 NAT 1개이며, 모든 경로의 실제 통신 성공까지 검증한 것은 아님 |
| Terraform | AWS 구성의 선언과 변경 계획 관리 | EKS 클러스터와 노드 그룹의 추가 계획 및 적용 후 일부 출력 회수 |
| EKS·관리형 노드 그룹 | Kubernetes 기반의 애플리케이션 실행 환경 마련 | 클러스터·노드 그룹 상태 보고, 노드 및 시스템 Pod 실행 상태 |
| Ansible·AWS CLI·IAM Role | Jenkins 이후 원격 작업과 AWS 접근의 연계 준비 | 팀원 로그의 SSH·도구·STS 점검 및 테스트 앱 실행 결과 |
| RDS DB 서브넷 그룹 | 향후 DB 배치에 사용할 서브넷 묶음 준비 | 서브넷 그룹 생성 완료 보고. DB 인스턴스나 데이터 이관은 별도 |

### 4. 구축 환경과 확인된 버전

#### 4.1 AWS·Kubernetes

| 항목 | 확인 내용 | 근거와 제한 |
| --- | --- | --- |
| VPC 서브넷 배치 | `ap-northeast-2a`, `ap-northeast-2c`에 public/app/data 각 1개씩, 총 6개 | VPC 맵과 서브넷 목록 이미지. 서브넷 6개가 `Available`이며 실제 EKS 노드의 AZ 배치와는 별도 |
| VPC 라우팅·외부 연결 | 라우팅 테이블 4개, IGW 1개와 NAT 1개 | VPC 맵 이미지. 표시된 연결 구조를 확인한 것이며 각 라우트의 통신 테스트를 대신하지 않음 |
| NAT Gateway 상태 | 해당 CLI 조회 결과의 1개가 `available` | 실제 첨부 원문 발췌. 엔드포인트·패키지·AWS API 통신 전체의 성공 증거는 아님 |
| EKS 서비스 지원 버전 응답 | `1.37`, 패치 `1.37.1`, `STANDARD_SUPPORT` | 실제 `describe-cluster-versions` 응답. 생성된 클러스터의 버전이나 배포 성공을 조회한 결과가 아님 |
| Terraform 변경 대상 | EKS 클러스터와 관리형 노드 그룹, plan에서 2개 추가 | 16:49:31 KST의 사용자 실행 결과 회수 요약. plan의 추가 개수를 apply 완료 개수로 바꿔 적지 않음 |
| Terraform 리소스 주소 | `aws_eks_cluster.smoke`, `aws_eks_node_group.workers` | plan에 등장한 코드 내 리소스 주소. 실제 AWS 식별자는 기록하지 않음 |
| 클러스터 Kubernetes 버전 | `1.37` | plan과 17:03:39 KST 적용 후 출력 요약 |
| 노드 Kubernetes 버전 | `v1.37.1-eks-9adbfea` | 17:16:13 KST 노드 출력 회수 내용 |
| 워커 OS·아키텍처 | Amazon Linux 2023, x86_64/amd64 | 계획과 노드 출력에서 확인된 범위. 미확인 세부 OS 릴리스는 추가하지 않음 |
| 워커 인스턴스 유형 | `t3.medium` | Terraform 계획에서 확인. 실제 EC2 인스턴스 유형의 별도 API 조회 결과는 이 기록에 없음 |
| 노드 그룹 크기 | desired 2, min 2, max 3 | Terraform 계획값. 현재 관찰된 Ready 노드 수는 2대이며 ASG 설정 전체를 별도로 검증한 것은 아님 |
| EKS API 접근 계획 | 프라이빗 엔드포인트 전용 | Terraform 계획 및 최신 인계 설계 기준. 노드의 외부 주소 유무만으로 API 엔드포인트 설정을 판정하지 않음 |
| EKS 연결 서브넷 계획 | 앱 서브넷 2개. 팀 인계 PR #15에는 각 서브넷에 워커 1대라는 담당자 보고가 있음 | 계획·담당자 보고와 독립 확인을 구분. 실제 노드별 AZ 라벨 원문은 아직 미확인 |
| 노드 그룹 적용 후 상태 | `ACTIVE` | 17:03:39 KST 출력 회수 요약 |
| Terraform 실행 버전 | 미확인 | 원본 실행 환경 또는 버전 출력 확보 후 보완 |
| kubectl 클라이언트 버전 | 미확인 | 노드 버전을 kubectl 클라이언트 버전으로 대신 기록하지 않음 |

#### 4.2 팀원 로그에서 확인한 Ansible 실행 도구

| 항목 | 로그에 기록된 버전 | 출처 |
| --- | --- | --- |
| Ansible Core | `2.16.3` | [Ansible 원격 점검 로그](../cicd/verification/ansible-remote-check.log) |
| Python | `3.12.3` | 같은 로그 |
| Git | `2.43.0` | 같은 로그 |
| AWS CLI | `2.42.4` | 같은 로그 |

이 값은 CI/CD 담당자의 원격 점검 로그에서 확인한 도구 버전이다. AWS 담당자가 도구 설치를 직접 수행했다는 실적으로 바꾸지 않는다. Jenkins·Ansible EC2의 세부 OS 이미지와 실제 설치 경로는 해당 원본 또는 인계 자료로 추가 확인한다.

### 5. 시간순 수행·확인 기록

모든 시각은 **2026-11-26 한국 시간(KST)** 기준이다. 대화 확인 시각, 화면에 표시된 제출 시각, 첨부 업로드 시각을 아래에서 구분한다. 별도 실행 타임스탬프가 없는 항목은 실제 작업 시작·종료 시각을 뜻하지 않으며, 파일 업로드 시각을 명령 실행·화면 캡처 시각으로 대신하지 않는다.

| 시각 | 수행·확인 내용 | 출처 유형 | 판정 |
| --- | --- | --- | --- |
| 09:45 | 도메인 등록 작업의 제출 시각 표시. 같은 결과 화면에 상태 `실패` 및 AWS Support 안내 표시 | 실제 콘솔 이미지 | 09:45는 화면의 제출 시각. 실패 확정 시각이나 캡처 시각으로 바꾸지 않음 |
| 11:25:29 | VPC, NAT Gateway, 서브넷 6개, 라우팅, DNS, 보안 그룹의 완료 상태 확인. Jenkins EC2는 팀원이 사용 중이며 도메인·ACM은 보류 | 사용자 완료 보고 | 기반 현황으로 기록. RDS DB 서브넷 그룹의 완료 근거는 아래 12:20 보고로 구분하며, 각 리소스를 모두 이날 새로 생성했다고 단정하지 않음 |
| 12:20:14 | RDS DB 서브넷 그룹 생성 완료 보고 | 사용자 완료 보고 | DB 인스턴스 생성·접속·이관과 구분 |
| 16:04:36 | Ansible EC2 인계, SSH 연결, 도구 설치, IAM Role을 통한 STS 인증 결과 전달. `eks:ListClusters` 권한 부족도 보고 | 팀원 보고 | 인계와 AWS 인증의 일부 경로 확인. EKS 작업 권한 전체가 확인된 것은 아님 |
| 16:49:31 | Terraform plan에 EKS 클러스터와 노드 그룹 2개 추가 표시. 버전, 엔드포인트, 서브넷, 인스턴스 유형, 크기 계획 확인 | 사용자 실행 결과 회수 요약 | 변경 예정 구성 확인. 이 시점의 plan을 배포 완료로 기록하지 않음 |
| 16:51:04 | EKS 지원 버전 조회 및 NAT Gateway `available` 결과를 포함한 텍스트 첨부 | 첨부 업로드 시각 | 업로드 시각만 확인. 명령의 실제 실행 시각은 이 값으로 확정하지 않음 |
| 17:03:39 | 적용 후 출력에서 클러스터 버전 `1.37`, 노드 그룹 상태 `ACTIVE` 확인 | 사용자 실행 결과 회수 요약 | 해당 출력 범위의 적용 후 상태 확인 |
| 17:16:13 | 노드 2대가 `Ready`, 시스템 Pod 6개가 `Running`, 관찰된 시스템 Pod의 재시작 횟수 모두 0인 출력 확인 | 사용자 실행 결과 회수 요약 | 노드·시스템 Pod의 관찰 시점 상태 확인. 서비스 배포와 장애 복구는 미검증 |

별도로 저장소에 있는 [Jenkins #8 테스트 앱 로그](../cicd/verification/smoke-test-build-8-ansible.log)는 팀원의 CI/CD 연계 검증 자료다. 해당 실행은 테스트 앱 성공을 기록하며 **EKS를 수정한 실행은 아니라는 범위**를 유지한다. 이 작업일지의 EKS 앱 배포 완료 근거로 사용하지 않는다.

### 6. 실제 확인 명령과 결과

#### 6.1 노드 상태 확인

노드의 준비 상태, Kubernetes 버전, 주소 표시, OS 정보를 확인한 명령은 다음과 같다.

```bash
kubectl get nodes -o wide
```

| 확인 항목 | 관찰 내용 | 해석 |
| --- | --- | --- |
| 노드 수·상태 | 2대 모두 `Ready` | 해당 시점의 노드 준비 상태를 확인 |
| Kubernetes 버전 | `v1.37.1-eks-9adbfea` | 노드 출력에서 확인한 버전 |
| OS | Amazon Linux 2023 | 확인된 OS 범위만 기록 |
| 외부 IP 표시 | 두 노드의 `EXTERNAL-IP`가 없음 | 외부 IP가 표시되지 않았다는 사실. 전체 외부 접근 통제 검증과 동일하지 않음 |
| 실제 노드별 AZ | 이 출력에서 별도 확인되지 않음 | 노드 2대라는 이유만으로 두 AZ 분산 완료를 판정하지 않음 |

실제 노드명, 관리 주소, AWS 계정·리소스 식별자는 공개 기록에서 제외했다. 보안 처리된 관찰 내용을 원본 출력처럼 보이게 새 터미널 표로 재생성하지 않는다.

#### 6.2 전체 네임스페이스 Pod 조회

실제 수행한 조회 명령은 다음과 같다. 이를 특정 네임스페이스만 조회한 다른 명령으로 바꿔 기록하지 않는다.

```bash
kubectl get pods -A
```

이 출력에서 확인된 `kube-system`의 시스템 Pod 상태는 다음과 같다.

| 구성 요소 | 확인된 Pod 수 | 각 Pod의 READY·STATUS | RESTARTS |
| --- | ---: | --- | --- |
| `aws-node` | 2 | `2/2 Running` | 각각 0 |
| `coredns` | 2 | `1/1 Running` | 각각 0 |
| `kube-proxy` | 2 | `1/1 Running` | 각각 0 |

위 표는 확인된 시스템 Pod 6개의 요약이다. 전체 클러스터에 다른 Pod가 전혀 없다는 의미나, 업무 애플리케이션이 배포됐다는 의미는 아니다. 재시작 횟수 0도 이 관찰 시점의 결과이며 장기 무장애 운영을 입증하는 측정값은 아니다.

#### 6.3 실행 위치와 권한 확인 범위

| 작업 | 확인된 실행 위치·주체 | 미확인 사항 |
| --- | --- | --- |
| Terraform plan 및 적용 후 출력 | 사용자 대화에서 해당 실행 결과를 확인 | 실제 실행 호스트, 작업 디렉터리, OS 계정, Terraform CLI 버전, 사용 IAM 주체의 정확한 연결 관계 |
| 두 kubectl 조회 | 사용자 대화의 실제 출력에 근거 | 실행 호스트, OS 계정, kubeconfig 컨텍스트, 인증 주체 및 권한 범위의 전체 원문 |
| EKS 지원 버전·NAT 상태 CLI 조회 | 실제 텍스트 첨부에 명령과 결과 포함 | 첨부 업로드 시각과 실제 실행 시각을 구분. 민감한 호스트·계정·주소는 공개 기록에서 제외 |
| Jenkins → Ansible SSH·도구·STS 점검 | 팀원의 저장소 로그와 인계 자료 | 동일 주체로 EKS 작업까지 가능한지는 별도 검증 필요 |
| Jenkins #8 테스트 앱 실행 | CI/CD 담당자의 저장소 로그 | EKS 수정·업무 앱 배포 검증으로 확대하지 않음 |

명령이 성공했다는 사실을 근거로 실제 실행 서버나 사용자를 추측해 채우지 않는다. 특히 사용자 kubectl 조회 성공만으로 Ansible 인스턴스 역할의 권한 문제가 해결됐다고 판단하지 않는다.

#### 6.4 원문을 확보한 AWS CLI 조회

`붙여넣은 텍스트(1).txt`에 포함된 실제 명령과 응답은 [보안 처리한 원문 발췌](verification/1126-aws-cli-masked.log)에서 확인한다. 아래는 해당 조회의 목적과 판정 범위다.

| 실제 조회 명령 | 확인한 결과 | 판정 범위 |
| --- | --- | --- |
| `aws eks describe-cluster-versions` | 서울 리전의 요청 버전 `1.37`, 패치 `1.37.1`, `STANDARD_SUPPORT` 응답 | EKS 서비스에서 제공하는 버전 정보 조회. 클러스터 생성·적용 완료 증거로 사용하지 않음 |
| `aws ec2 describe-nat-gateways` | 해당 조회 결과에 NAT Gateway 1개, 상태 `available` | NAT 리소스의 조회 시점 상태 확인. 실제 통신 경로별 접속 성공은 추가 검증 대상 |

전체 인자와 출력은 원문 발췌에 보존한 범위를 따르며, 확인하지 않은 옵션이나 결과를 만들어 보충하지 않는다.

### 7. 팀원 인계와 최신 공통 정책 대조

관련 인계는 [Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)과 [Ansible 인계 문서](../cicd/ansible/HANDOFF.md)를 기준으로 추적한다.

| 연계 항목 | 현재 확인된 내용 | 후속 확인 |
| --- | --- | --- |
| Jenkins → Ansible | 팀원 로그에서 SSH 연결, Ansible local ping 및 도구 확인 | 배포 시 사용할 계정·경로·역할의 최종 인계 상태 |
| Ansible → AWS | STS 인증 성공 기록 | STS 성공과 EKS 관리 권한은 별개. 필요한 작업별 권한과 Kubernetes 접근 확인 |
| Ansible → EKS | [팀 인계 PR #15](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/15)에서 Access Entry 및 `notice` namespace / `smoke-deployers` RBAC 설정 진행 중으로 보고 | 완료 후 같은 Ansible 주체로 접근·권한을 검증해야 하며 실제 앱 배포 결과는 별도 |
| CI 실행 방식 | 최신 공통 문서는 Poll SCM을 기본으로 정함 | 기존 AWS README의 Webhook 조건과 차이를 기록하고 공통 정책에 맞춰 인계 설명 정리 |
| 애플리케이션 접속 | 최신 공통 정책은 초기 HTTP 사용 후 HTTPS 전환을 협의 | 최종 HTTPS 목표와 초기 접속 방식을 구분. HTTPS 구축 완료로 표현하지 않음 |
| EKS 네트워크 | 프라이빗 엔드포인트 및 앱 서브넷 2개를 사용하는 설계. VPC 이미지에서 두 AZ의 앱 서브넷 존재 확인 | 실제 EKS 연결 관계, 노드별 AZ 및 접근 경로 확인 |

이 차이는 실제 AWS 구성을 임의로 바꿀 근거가 아니다. [IP·통신 설계](../docs/architecture/ip-plan.md)와 최신 인계 문서를 기준으로 설명을 맞추고, 인프라 변경이나 미합의 설정은 Issue에서 협의한다.

### 8. 오류·보류·검증 한계

#### 8.1 Ansible 역할의 EKS 조회 권한

16:04:36 KST 팀원 보고에는 `eks:ListClusters` 권한 부족이 포함됐다. 같은 시점의 STS 인증 성공은 AWS 인증 주체가 확인됐다는 근거이며, 모든 EKS 작업이 허용됐다는 근거는 아니다.

현재 이 기록에는 **동일 Ansible 역할로 해당 권한 문제를 재확인하고 해결한 결과**가 없다. 이후 다른 실행 문맥에서 노드 조회에 성공했다는 이유로 이 오류를 해결 완료로 바꾸지 않는다. 필요한 실제 작업, 적용 역할, 재현 결과를 인계 자료와 대조해 최소 권한 범위를 정하고 다시 확인한다.

#### 8.2 도메인·ACM 및 후속 서비스

- 실제 도메인 등록 결과 화면에 상태 `실패`와 AWS Support 문의 안내가 표시된다. 화면의 제출 시각은 2026-11-26 09:45 KST이며, 실패 확정·캡처 시각을 뜻하지 않는다.
- 별도 화면에는 `Given domain is unavailable` 경고가 표시된다. 두 화면의 상세 실패 원인이나 등록 실패와 경고의 인과관계는 확인된 내용 이상으로 추정하지 않는다.
- 이후 사용자 보고에서 도메인·ACM 작업은 보류로 정리됐다. **실제 등록 실패 이력과 이후 보류 상태를 함께 기록**하며, ACM 발급까지 실패했다는 의미로 확대하지 않는다.
- 초기 HTTP 운영과 추후 HTTPS 협의라는 최신 공통 정책을 함께 반영한다.
- RDS DB 서브넷 그룹 생성 완료를 DB 인스턴스 생성·애플리케이션 DB 연결·이관 성공으로 확대하지 않는다.
- 업무 앱의 EKS 배포, ALB 대상 상태·전환·복귀, DB·첨부 이관, 워커 중단 중 서비스 유지 및 교체 시간은 아직 이 기록의 실제 검증 결과가 아니다.

#### 8.3 재현 가능한 원본의 부족

현재 이 문서에 반영한 Terraform 자료는 plan 및 적용 후 출력의 회수 요약이다. 실제 사용한 `.tf` 파일, 변수 정의, 모듈 구성, 실행 경로와 실행 버전 전체를 대조한 상태가 아니므로 같은 환경을 그대로 재구축할 수 있다고 보장하지 않는다.

실제 구성 원본이 확보되면 민감정보를 제거한 파일과 필요한 실행 순서를 함께 연결한다. 확보하지 못한 Terraform HCL, 설치 명령, IAM 정책, kubeconfig 또는 성공 로그를 기억과 추정만으로 작성하지 않는다. 이미 확인한 부분을 사용자에게 다시 제출하도록 요구하기보다, 재현과 검증에 정말 필요한 누락 항목만 확인한다.

### 9. 진행률과 완료 판정

진행률은 [기존 집계 기준](../docs/progress/README.md), [증빙 등록](../docs/progress/evidence.json), [집계 코드](../tools/progress/report.py)에 따른다. 이 작업일지의 분량이나 기술 이름의 등장만으로 점수를 높이지 않는다.

| 이정표 | 이번 기록의 위치 | 추가로 필요한 검증 |
| --- | --- | --- |
| AWS1 · 두 AZ의 EKS 기반 | EKS 계획·상태 보고와 노드·시스템 Pod의 부분 실행 확인. VPC의 두 AZ 서브넷 존재는 실제 이미지로 확인 | 실제 EKS 연결 관계와 노드 배치 근거, 구성 원본 또는 이정표를 충족하는 구성 증빙 |
| AWS2 · HTTPS와 전환·복귀 | 초기 HTTP 및 추후 HTTPS 정책 대조 단계 | 실제 리스너·인증서·전환·복귀 구성과 실행 결과 |
| AWS3 · 게시글·첨부 이관 | DB 서브넷 그룹 준비 상태 | 실제 이관, 전후 건수·본문·파일 해시 대조 |
| AWS4 · 워커 교체·장애 관찰 | 노드가 Ready인 현재 상태 확인 | 워커 중단 중 서비스 영향, 교체 시간, 관찰·알림 결과 |

기존 진행률 파일을 갱신할 때는 최신 내용을 확인하고 AWS 항목만 다룬다. 다른 팀원의 기록이나 점수는 변경하지 않는다. 자동 집계 결과와 실제 인수 검증의 차이는 최종 보고에 함께 설명한다.

이번 AWS 증빙 등록 범위는 **AWS1의 `verification`에 노드 관찰 요약 파일을 연결하는 것**이다. 해당 기록이 대화 회수 요약이며 두 노드의 실제 AZ 배치는 미확인이라는 제한을 관찰 설명에 유지한다. 집계용 `implementation`과 자동 인식되는 구성 근거가 없으므로 이 등록만으로 AWS1 점수는 올라가지 않고 **0점으로 유지된다**. 다른 팀원의 기존 증빙은 보존한다.

### 10. 실제 이미지와 발표 자료

아래 7장은 실제 작업 화면을 보안 처리한 사본이다. 민감정보 영역을 불투명하게 제거했으며, 제거 영역 밖의 픽셀이 원본과 같고 이미지 메타데이터가 제거됐음을 검수했다. 캡처 시각이 별도로 확인되지 않은 이미지의 업로드 시각을 실제 캡처 시각으로 기록하지 않는다. 화면에 표시된 작업 제출 시각도 캡처 시각과 구분한다.

#### 그림 01. 두 AZ의 VPC 리소스 맵

![그림 01. 두 AZ의 서브넷 6개와 라우팅 및 네트워크 연결](evidence/1126-vpc-map-masked.png)

- **목적:** 실제 VPC에서 서브넷·라우팅·외부 연결의 구성을 확인한다.
- **확인 결과:** `ap-northeast-2a`와 `ap-northeast-2c`에 public/app/data 서브넷이 각각 배치돼 총 6개다. 라우팅 테이블은 4개이며, 네트워크 연결 2개는 IGW 1개와 NAT 1개다.
- **제한:** 리소스 맵은 연결 구조의 증빙이다. 경로별 통신 성공이나 EKS 노드의 두 AZ 배치까지 확인한 화면은 아니다.
- **발표 용도:** AWS 네트워크 계층과 두 AZ의 서브넷 분리를 설명하는 대표 구성 자료.

#### 그림 02. 서브넷 6개의 상태

![그림 02. public app data 서브넷 6개 Available](evidence/1126-subnets-masked.png)

- **목적:** 계획한 서브넷이 실제 목록에 존재하고 어떤 상태인지 확인한다.
- **확인 결과:** public/app/data 각 두 개, 총 6개 서브넷이 `Available`로 표시된다.
- **제한:** 서브넷 상태만으로 인스턴스 배치, 라우트·ACL·SG 전체 적합성이나 서비스 접속을 판정하지 않는다.
- **발표 용도:** VPC 설계와 실제 생성된 서브넷 목록을 대조하는 증빙.

#### 그림 03. 서비스별 보안 그룹 목록

![그림 03. 서비스별 보안 그룹 목록](evidence/1126-security-groups-masked.png)

- **목적:** 서비스별 보안 그룹과 Jenkins·Ansible 연계에 사용한 그룹의 존재를 확인한다.
- **확인 결과:** Jenkins·Ansible 및 다른 서비스용 보안 그룹이 목록에 표시된다. 원본 대조에서 Jenkins SG의 ID와 그림 04 SSH 규칙의 소스 SG ID가 일치함을 확인했다. 실제 ID는 공개 사본에서 제거했다.
- **제한:** 그룹의 이름이나 태그는 개별 허용 규칙 전체 또는 해당 서비스의 구축 완료를 입증하지 않는다.
- **발표 용도:** AWS 접근 통제의 서비스별 분리와 Jenkins → Ansible 규칙 대조 근거.

#### 그림 04. Jenkins SG를 소스로 허용한 Ansible SSH 규칙

![그림 04. Ansible 보안 그룹의 SSH TCP 22 인바운드 규칙](evidence/1126-ansible-ssh-rule-masked.png)

- **목적:** Jenkins에서 Ansible로 들어오는 SSH 접근의 인바운드 규칙을 확인한다.
- **확인 결과:** Ansible 보안 그룹의 규칙 1개가 SSH, TCP, 포트 22이며, 원본 소스 SG는 그림 03의 Jenkins SG와 일치한다.
- **제한:** 이 이미지는 규칙 설정 증빙이다. 실제 SSH 접속 성공은 별도의 팀원 원격 점검 로그를 근거로 판단한다.
- **발표 용도:** CI/CD 원격 실행을 위한 네트워크 허용 설정과 실제 접속 검증을 구분해 설명하는 자료.

#### 그림 05. 아웃바운드 허용 규칙

![그림 05. 모든 트래픽을 허용하는 IPv4 아웃바운드 규칙](evidence/1126-outbound-rule-masked.png)

- **목적:** 제공된 아웃바운드 설정 화면의 실제 허용 범위를 확인한다.
- **확인 결과:** IPv4 아웃바운드 규칙 1개가 모든 트래픽, 전체 프로토콜·전체 포트, 대상 `0.0.0.0/0`으로 표시된다.
- **제한:** 화면에 보안 그룹 이름이 없어 어느 SG의 규칙인지 확정하지 않는다. 이 규칙을 Ansible 또는 Jenkins SG의 설정이라고 임의 배정하지 않는다.
- **발표 용도:** 규칙의 허용 범위와 증빙에서 확인할 수 없는 소속 정보를 함께 설명하는 설정 검토 자료.

#### 그림 06. 도메인 등록 실패와 지원 문의 안내

![그림 06. 도메인 등록 실패 상태 및 AWS Support 안내](evidence/1126-domain-registration-failed-masked.png)

- **목적:** 도메인 등록 과정에서 실제로 발생한 실패와 후속 안내를 기록한다.
- **확인 결과:** 작업 유형은 도메인 등록, 상태는 `실패`이며 AWS Support 문의 안내가 표시된다. 화면의 제출 시각은 2026-11-26 09:45 KST다.
- **제한:** 09:45는 작업 제출 시각이다. 정확한 실패 확정 시각·캡처 시각·내부 실패 원인이나 지원 문의 완료 여부는 이 화면으로 확정하지 않는다.
- **발표 용도:** 외부 서비스 등록 문제와 도메인·ACM 후속 작업을 보류하게 된 이력 설명.

#### 그림 07. 도메인 사용 불가 경고

![그림 07. 도메인 등록 시 사용 불가 경고](evidence/1126-domain-unavailable-masked.png)

- **목적:** 별도 등록 화면에서 표시된 도메인 사용 불가 경고를 보존한다.
- **확인 결과:** 등록 실패 알림과 `Given domain is unavailable` 문구가 표시된다. 실제 도메인 문자열은 제거했다.
- **제한:** 경고 문구만으로 등록 실패의 상세 원인, 도메인 소유 상태 또는 그림 06과의 인과관계를 확정하지 않는다.
- **발표 용도:** 등록 문제의 실제 사용자 화면과 이후 확인이 필요한 사항을 제시하는 장애 기록.

발표에서는 **기반 구성 → EKS 실행 상태 확인 → CI/CD 연계 준비**의 순서로 설명할 수 있다. 실제 측정하지 않은 배포 시간 단축, 성능 향상, 장애 복구 시간이나 비용 절감률은 수치로 제시하지 않는다.

### 11. 다음 작업 — 우선순위

1. **EKS 실제 구성과 실행 출처 보완:** 사용한 Terraform 원본 및 설정 내보내기를 대조하고, 이미지로 확인한 앱 서브넷과 EKS의 실제 연결 관계 및 노드 AZ 라벨을 확인한다. 실행 호스트·사용자·컨텍스트도 근거가 있는 범위에서 보완한다.
2. **Ansible 역할과 EKS 접근 검증:** Issue #11 및 인계 문서와 대조해 필요한 작업별 권한을 확인하고, `eks:ListClusters` 문제의 현재 상태를 같은 주체로 재확인한다. 불필요한 광범위 권한을 추가하지 않는다.
3. **실제 후보 앱 배포 검증:** 팀원과 배포 대상·이미지·매니페스트를 맞춘 뒤 실제 EKS 실행 결과와 상태 검사 결과를 확보한다. Jenkins #8 테스트 앱 성공을 이 단계의 완료로 대신하지 않는다.
4. **서비스 접속과 전환·복귀 검증:** 초기 HTTP 기준 및 추후 HTTPS 협의를 반영하여 ALB 연결·대상 상태·전환·복귀를 순서대로 확인한다.
5. **DB·첨부 이관 및 운영 검증:** DB 인스턴스와 연결부터 확인하고, 실제 이관 전후 건수·본문·해시를 대조한다. 이후 워커 장애 영향·교체 시간·모니터링·비용을 실측한다.
6. **증빙과 문서 일치 확인:** 보안 처리된 실제 이미지·원본 로그·설정 파일을 연결하고, 진행률과 README의 상태가 증빙 범위를 넘지 않는지 검토한다.

### 12. 출처와 기록 이력

| 출처 | 시각 또는 위치 | 이번 문서에 사용한 내용 |
| --- | --- | --- |
| 도메인 등록 결과 이미지 | 화면의 제출 시각 2026-11-26 09:45 KST · [그림 06 원본의 보안 처리 사본](evidence/1126-domain-registration-failed-masked.png) | 실제 등록 실패 및 AWS Support 안내. 제출·실패 확정·캡처 시각을 구분 |
| 「IAM 권한 준비」 사용자 발언 | 2026-11-26 11:25:29 KST | 기존 AWS 기반 완료 상태, Jenkins EC2 사용, 도메인·ACM 보류 |
| 같은 대화 사용자 발언 | 2026-11-26 12:20:14 KST | RDS DB 서브넷 그룹 생성 완료 보고 |
| 같은 대화의 팀원 인계 보고 | 2026-11-26 16:04:36 KST | Ansible 인계·SSH·도구·STS 및 EKS 조회 권한 문제 |
| 같은 대화 사용자 실행 결과의 회수 요약 | 2026-11-26 16:49:31 KST | Terraform plan의 EKS·노드 그룹 계획 |
| 실제 첨부 `붙여넣은 텍스트(1).txt` | 업로드 2026-11-26 16:51:04 KST · [AWS CLI 원문 발췌](verification/1126-aws-cli-masked.log) | EKS 서비스 지원 버전 조회와 NAT Gateway 1개 `available`. 업로드 시각은 명령 실행 시각이 아님 |
| 같은 대화 사용자 실행 결과의 회수 요약 | 2026-11-26 17:03:39 KST | 적용 후 버전·노드 그룹 상태 |
| 같은 대화 사용자 실행 결과의 회수 요약 | 2026-11-26 17:16:13 KST | 실제 두 kubectl 명령, 노드 및 시스템 Pod 상태 |
| 실제 작업 이미지 7장 | 위 그림 01~07의 실제 파일. 캡처 시각이 없는 이미지는 업로드 시각과 혼동하지 않음 | 두 AZ 서브넷·라우팅·SG·SSH·아웃바운드 설정 및 도메인 실패. 불투명 제거 영역 밖의 원본 픽셀 일치와 메타데이터 제거 검수 |
| 팀원의 실제 원격 점검 로그 | [ansible-remote-check.log](../cicd/verification/ansible-remote-check.log) | 도구 버전, Jenkins → Ansible SSH, local ping, STS 결과 |
| 팀원의 실제 테스트 앱 로그 | [smoke-test-build-8-ansible.log](../cicd/verification/smoke-test-build-8-ansible.log) | Jenkins #8 테스트 앱 성공 및 EKS 수정 없음의 범위 |
| 최신 공통 설계·인계 | [IP·통신 설계](../docs/architecture/ip-plan.md), [Ansible HANDOFF](../cicd/ansible/HANDOFF.md) | Poll SCM, 초기 HTTP·추후 HTTPS 협의, 프라이빗 EKS와 앱 서브넷 계획 |
| 인계 추적 | [Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11) | 파트 간 접근·권한·배포 인계의 후속 확인 |

공개 문서에는 키·토큰·비밀번호·인증 파일·실제 관리 주소·AWS 계정 및 리소스 식별자를 포함하지 않는다. 위 링크가 가리키는 자료도 같은 기준으로 검토하며, 검증하지 않은 상태를 완료로 고쳐 적지 않는다.

### 13. 같은 날 병합된 팀 공유 인계 기록 보존

이 문서를 준비하는 동안 [PR #15](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/15)가 `main`에 병합됐다. 기존 AWS 작업일지에 추가된 아래 보고를 함께 보존한다. 구성·검증 결과를 독립 재실행한 증거와 구분하며, 최신 상세 인계는 [EKS 구축 보고](infrastructure/eks-handoff-2026-11-26.md)를 따른다. 해당 보고의 서브넷별 워커 배치와 이번에 회수한 노드 출력 요약을 함께 기록하되, 노드별 AZ 원문을 별도 확보한 것으로 표시하지 않는다.

**담당자 보고** — Terraform으로 EKS와 Managed Node Group 구축 완료. 서울 리전, Kubernetes 1.37, 워커 v1.37.1-eks-9adbfea (버전은 보고값), t3.medium 2대, Amazon Linux 2023 x86_64, 두 프라이빗 앱 서브넷, Private Only API. 워커 2/2 Ready, 시스템 Pod 6/6 Running, Restart 0회로 보고됨.

**현재 진행 중** — Ansible 전용 IAM Role의 EKS Access Entry 및 notice namespace / smoke-deployers RBAC 설정. 완료 후 CI/CD 담당자에게 접속·권한 검증 요청 예정.

**후속 작업** — AWS Load Balancer Controller, ALB Blue/Green 대상 그룹 구성. 실제 앱 배포, RDS/EFS 인계, 트래픽 전환과 복구 검증은 별도.

**증빙** — [담당자 보고 및 인계 현황](infrastructure/eks-handoff-2026-11-26.md). Terraform 원본 및 실제 화면·로그 추가 제출 필요. 민감값은 제외했으며 공식 진행률 등록은 원본 근거 확보 후 진행.
