# 발표 자료 후보

최종 발표(12/9)에 쓸 캡처·로그·도식을 모으는 색인이다. 캡처를 올릴 때 한 줄씩 추가하면 발표 준비 때 슬라이드 순서대로 옮기기만 하면 된다.

**규칙**　민감값을 가린 사본(`*-masked.png`)만 링크한다. 슬라이드 설명은 “무엇을 했다”가 아니라 **“이 화면이 무엇을 증명하는가”**로 쓴다.

## DAY7 최종 발표 및 시연 준비 (12/04)

[CI/CD 최종 발표·공동 시연 준비](cicd-day7-final-demo.md) — 기존 실측·마스킹 캡처 연결 및 공동 장면 인계 기준. 신규 실행 또는 녹화 완료 아님.

## 최신 CI/CD 발표 인계 (12/02)

[강찬영 대표 트러블슈팅·슬라이드 구성](cicd-day5-storyboard.md) · [최종 성능 그래프](../../cicd/evidence/1202-performance-final.svg) · [AS-IS/TO-BE](../../cicd/evidence/1202-pool-architecture.svg) · [실제 마스킹 캡처 32장](../../cicd/evidence/1202-afternoon-screenshot-index.md). 1,000 VU 동일조건 503 4,618→0, 1,500 VU PASS, 2,000 VU 자동 중단. 오전의 무중단/롤백 근거와 분리해 발표한다.

## 슬라이드 흐름 (초안)

| # | 장 | 담는 내용 | 담당 |
| ---: | --- | --- | --- |
| 1 | 문제 정의 | 고객 시나리오 · 조건 3가지 | 이준호 |
| 2 | 전체 아키텍처 | 온프레미스 ↔ AWS ↔ CI/CD 구성도 | 전원 |
| 3 | 네트워크 분리·접근 통제 | 허용·차단 결과, 절체 시간, IDS 탐지 | 강민서 |
| 4 | 서버 정비·원본 보존 | 백업·해시 목록, 운영 메일 수신 | 이준호 |
| 5 | AWS 이관·가용성 | 이관 대조표, 워커 장애 복구 시간 | 이우빈 |
| 6 | 무중단 배포·자동 롤백 | 커밋 → Jenkins → ECR → Green → 전환, 실패 0건 · 롤백 시간 | 강찬영 |
| 7 | 운영 알림 통합 | 알림 4종 수신 화면 | 이준호 |
| 8 | 비용·회고 | 예상 vs 실제 비용, 남은 과제 | 이우빈 · 전원 |

## 증빙 색인

| 날짜 | 파트 | 파일 (가린 사본) | 이 화면이 증명하는 것 | 슬라이드 설명 문구 | 장 |
| --- | --- | --- | --- | --- | ---: |
| 11/26 | 서버 | [1126-11-ansible-common-playbook-masked.png](../../server/evidence/2026-11-26/1126-11-ansible-common-playbook-masked.png) | mgmt 한 곳에서 3대 서버 기본 설정을 코드로 일괄 적용(failed=0) | 서버 표준화 자동화 — 손으로 하던 설정을 플레이북 한 번으로 | 4 |
| 11/26 | 서버 | [1126-12-data-lvm-mount-masked.png](../../server/evidence/2026-11-26/1126-12-data-lvm-mount-masked.png) | 데이터 디스크를 LVM 으로 첨부(5G)·DB(4G)로 나누고 확장용 디스크를 남김 | 디스크 부족 문제를 볼륨 분리와 무중단 확장으로 대비 | 4 |
| 11/26 | 서버 | [1126-13-mariadb-smoke-board-masked.png](../../server/evidence/2026-11-26/1126-13-mariadb-smoke-board-masked.png) | 이관 기준 DB 가 분류별 8건으로 구성되고 대조 뷰가 본문 해시를 계산 | 이관 전후 비교 기준값 확보 | 4 |
| 11/26 | 서버 | [1126-19-notice-health-ok-masked.png](../../server/evidence/2026-11-26/1126-19-notice-health-ok-masked.png) | web 의 Tomcat 공지 앱이 data 의 MariaDB 를 읽어 8건 응답 | 온프레미스 3-Tier 동작 | 4 |
| 11/26 | 서버 | [1126-07-trouble-l2-loop-ping-dup-masked.png](../../server/evidence/2026-11-26/1126-07-trouble-l2-loop-ping-dup-masked.png) | GNS3 이중 연결로 생긴 L2 루프 증상(응답 중복·지연 증가) | 장애 원인 분석 사례 — 이중 경로 제거로 해결 | 4 |
| 11/26 | AWS | [VPC 리소스맵](../../aws/evidence/1126-vpc-map-masked.png) | 두 AZ의 public/app/data 서브넷 6개와 라우팅·IGW/NAT 항목 | 서비스 계층을 두 AZ에 나눈 기반 구성. EKS 노드의 실제 AZ 배치 검증은 별도 | 2 |
| 11/26 | AWS | [서브넷 상태](../../aws/evidence/1126-subnets-masked.png) | 서브넷 6개가 모두 Available | 네트워크 기반의 실제 콘솔 상태 확인 | 5 |
| 11/26 | AWS | [보안 그룹 목록](../../aws/evidence/1126-security-groups-masked.png) | 서비스별 SG가 존재함 | 서비스 목적별 SG 구성. 이름만으로 규칙 전체 적용을 입증하지 않음 | 3 |
| 11/26 | AWS | [Ansible 인바운드](../../aws/evidence/1126-ansible-ssh-rule-masked.png) | SSH/TCP 22의 출발지 SG 참조. 원본 SG 목록과 대조해 Jenkins SG임을 확인 | Jenkins에서 Ansible로 연결하는 허용 경계. SSH 성공은 팀원 로그로 별도 확인 | 6 |
| 11/26 | AWS | [아웃바운드 규칙](../../aws/evidence/1126-outbound-rule-masked.png) | 모든 트래픽·전체 포트·0.0.0.0/0 규칙 1개 | 실제 설정과 최소 권한 목표의 차이. 화면만으로 소속 SG는 확정할 수 없음 | 8 |
| 11/26 | AWS | [도메인 등록 실패](../../aws/evidence/1126-domain-registration-failed-masked.png) | 11/26 09:45 KST 제출 건의 실패와 AWS Support 안내 | 실패를 기록하고 초기 HTTP·추후 HTTPS 전환 기준과 연결 | 8 |
| 11/26 | AWS | [도메인 사용 불가](../../aws/evidence/1126-domain-unavailable-masked.png) | Given domain is unavailable 오류 | 성공 자료와 실패 자료를 분리해 원인 확인 범위를 기록 | 8 |
| 11/26 | AWS | [EKS 관찰 요약](../../aws/verification/1126-eks-observations.log) | 실제 대화 출력에서 노드 2대 Ready·시스템 Pod 6개 Running 회수 | Kubernetes 기반의 관찰 시점 상태. 원본 스크린샷·노드 AZ·업무 앱 배포 증거와 구분 | 5 |
| 11/26 | AWS | [CLI 원문 공개용 발췌](../../aws/verification/1126-aws-cli-masked.log) | EKS 1.37 지원 조회와 NAT Gateway 1개 available | 지원 버전 조회는 클러스터 배포 증거와 다름. NAT는 실제 사용자 제출 출력 | 5 |

### AWS 자료 사용 범위

11/26은 자료 정리·업로드 기준일이다. 화면에 시각이 보이는 도메인 등록 실패 자료 외의 원본은 정확한 캡처 시각과 리소스 생성 시각을 단정하지 않는다. 실제 스크린샷의 민감 부분만 불투명하게 제거하고 메타데이터를 지웠으며 성공 화면을 생성하지 않았다. 실패·보류·미검증 자료를 성과 지표로 바꾸지 않는다.

[AWS 상세 설명·출처](../../aws/WORKLOG.md) · [AWS 현황](../../aws/README.md)

## AWS · 11/27 실제 구축 화면 (11/28 회수)

담당: 이우빈. 각 자료의 출처·업로드 시각·증명 범위는 [AWS 작업일지](../../aws/WORKLOG.md)와 [구성 기록](../../aws/infrastructure/1127-console-configuration.md)에 있다. 실제 원본을 마스킹한 사본이며 생성 전 설정 양식은 성공 증빙에 포함하지 않았다.

| 발표 후보 | 실제 화면 | 설명과 한계 |
| --- | --- | --- |
| Blue/Green 대상 준비 | [Blue](../../aws/evidence/1127-alb-blue-targets-masked.png), [Green](../../aws/evidence/1127-alb-green-targets-masked.png) | 대상 그룹 각각 Healthy 2개. 팀원 파이프라인의 전환·복귀 로그와 함께 설명 |
| HTTP 경로와 리스너 | [test-v2 응답](../../aws/evidence/1127-alb-http-response-masked.png), [HTTP80 리스너](../../aws/evidence/1127-alb-http-listener-masked.png) | 실제 정적 시험 응답 및 Blue100/Green0. HTTPS 완료로 제시하지 않음 |
| DB 대상 준비 | [DB subnet group](../../aws/evidence/1127-rds-subnet-group-masked.png), [RDS](../../aws/evidence/1127-rds-instance-masked.png) | 두 AZ DB subnet group 및 RDS 사용 가능·private. EKS 두 AZ 배치 또는 DB 복원 무결성과 구분 |
| 공유 파일 저장소 | [EFS Access Point](../../aws/evidence/1127-efs-access-point-masked.png) | 사용 가능·UID/GID1500. 실제 마운트·해시 검증은 별도 |
| 이관 원본과 S3 대상 | [버킷](../../aws/evidence/1127-s3-bucket-masked.png), [객체](../../aws/evidence/1127-s3-object-masked.png) | S3 객체1개·표시크기와 원본 목록 대응. [원본 기준값](../../aws/verification/1127-handoff-source-baseline-masked.log)은 온프레미스이며 RDS 복원 후 결과가 아님 |
## AWS · DAY2 재조회 보완 자료

11/27 수행 결과를 11/28에 보완했다. 기존 다른 파트의 후보와 AWS9장은 유지한다. 원본과 마스킹 사본을 대조한 신규 이미지는 아래3장이다.

| 후보 | 경로 | 설명·증명 범위 |
| --- | --- | --- |
| ALB 포트 규칙 | [ALB SG](../../aws/evidence/1127-alb-security-group-masked.png) | 저장된 TCP80·443 규칙. 소스 범위는 화면 밖이며 HTTPS 완료와 구분 |
| DB 접속 경계 | [RDS SG](../../aws/evidence/1127-rds-security-group-masked.png) | TCP3306 출발지 Bastion/EKS cluster SG. 실제 접속·복원은 별도 사용자 결과 |
| 공유 파일 접속 경계 | [EFS SG](../../aws/evidence/1127-efs-security-group-masked.png) | TCP2049 출발지 EKS cluster SG. 파일 공유 시험은 별도 사용자 결과 |
| 두 AZ 실행·권한 인계 | [EKS 과정](../../aws/infrastructure/1127-eks-access-and-controller.md) | 노드2개 Ready·2a/2c, 접근 그룹 정정, chart3.6.2 설치 결과. 전체 설정 원문은 미확보 |
| 데이터 보존 검증 | [이관 대조표](../../aws/migration/1127-source-and-target-evidence.md) · [실행 발췌](../../aws/verification/1127-recovered-user-results.log) | 실제 원본과 RDS14/1/6·digest, EFS/S3 첨부189,525bytes·SHA 일치. 새 AWS 재실행이 아닌 사용자 출력 회수 대조 |
| 성공과 남은 시험 구분 | [운영 기록](../../aws/operations/1127-sync-and-handoff.md) | 수동 Job Complete1/1과 CronJob suspend=True를 함께 설명. 정기 자동화 성공으로 제시하지 않음 |

## DAY3 발표 자료 후보 (11/30)

- [실제 JSP CI #18](../../cicd/verification/1130-notice-ci-build-18-auto.log): SCM 자동 감지, 테스트 8/8, Maven·Docker·ECR 검증 화면/로그의 근거.
- [Green 업무 앱 기능·AWS 인계](../../cicd/verification/1130-green-functional-check.md): 실제 RDS/EFS 연동, 교차 Pod CRUD 및 기존 첨부 무결성, Slack 연결. 대화 요약/인계와 원본 발췌의 증거 수준 구별. 원본 캡처 추가 확보 전 화면 생성하지 않음.

- [DAY3 실제 JSP 무중단 관측 및 자동 롤백](../../cicd/verification/1130-jsp-live-rollback.md): 발표용 KPI 전환 21.69초/복귀 23.93초/262건 실패0. 합성 실패 시험으로 범위 표기, Jenkins 원본 CSV 아티팩트 별도.

## 11/30 12:58 전체 자동 연쇄 성공

[실측 근거](../../cicd/verification/1130-full-cicd-auto-release.md): 12:58 실제 자동 연쇄 SUCCESS: SCM→CI #25→JSP release, Blue 신규 1bf8322 patch·Ready2/Healthy2·기능 PASS, Green→Blue 전환 21.97초, HTTP 148/148·실패0, CSV/로그 아카이브, Slack 발송 성공. 하위 잡 약 6분57초(상위 CI 제외). 이전 합성 롤백 262/262와 별도 실측. 상위 #25 콘솔/해시 세부 및 워커 장애·HTTPS·시험 데이터 정리 별도.

## Redis 장애 대응 발표 근거 (11/30)
- [정제 실행 결과](../../cicd/verification/1130-redis-live-candidate.md) · [실측 요약 도식](../../cicd/evidence/1130-redis-results-summary.svg): 실제 EKS 후보 100건 HIT/실패0, 격리 연결 오류에도 RDS Fallback HTTP200 4/4, 별도 정상 설정 HIT 4/4. 기존 운영 슬롯/ALB 유지. 실제 Redis 전체 장애 또는 동일 프로세스 복구로 표현하지 않으며 정식 성능 개선율은 추후 동등 조건 실측으로 제시.

### Redis 실제 마스킹 캡처
- [1130-01-elasticache-masked.png](../../cicd/evidence/2026-11-30/redis/1130-01-elasticache-masked.png) — ElastiCache 7.1.0 단일 노드 Available, TLS 및 저장 암호화.
- [1130-02-redis-commands-masked.png](../../cicd/evidence/2026-11-30/redis/1130-02-redis-commands-masked.png) — TLS/AUTH PONG, SET·GET·TTL52·DEL1·GET nil 및 임시 Pod 삭제.
- [1130-03-secret-patch-masked.png](../../cicd/evidence/2026-11-30/redis/1130-03-secret-patch-masked.png) — Kubernetes Redis Secret patch 성공.
- [1130-04-secret-pong-masked.png](../../cicd/evidence/2026-11-30/redis/1130-04-secret-pong-masked.png) — Secret 주입 Pod PONG 및 삭제.
- [1130-05-baseline-masked.png](../../cicd/evidence/2026-11-30/redis/1130-05-baseline-masked.png) — Redis OFF 후보 8/8 HTTP200 및 Blue unchanged.
- [1130-06-redis-hit-masked.png](../../cicd/evidence/2026-11-30/redis/1130-06-redis-hit-masked.png) — 실제 Green ON 8/8 HIT 및 Blue unchanged.
- [1130-07-benchmark-masked.png](../../cicd/evidence/2026-11-30/redis/1130-07-benchmark-masked.png) — 100/100 HIT 평균15.61ms P95 51.46ms.
- [1130-08-fallback-recovery-masked.png](../../cicd/evidence/2026-11-30/redis/1130-08-fallback-recovery-masked.png) — 격리 FALLBACK 4/4, 별도 정상 HIT 4/4, 임시 Pod 삭제 및 기존 배포 유지.
- [1130-09-target-draining-masked.png](../../cicd/evidence/2026-11-30/redis/1130-09-target-draining-masked.png) — ALB 기존 Target draining 2개, 신규 healthy 2개.

## 11/30 DAY3 AWS 발표 후보 — 실제 캡처9장 보완

담당: 이우빈. 최초 PR #48의 화면 전사에 실제 원본을 확인·마스킹한9장을 보완했다. 전체 출처와 업로드 시각은 [증빙 색인](../../aws/verification/1130-day3-evidence.md), 번호별 목적·한계는 [WORKLOG](../../aws/WORKLOG.md)에 있다. 캡처 업로드 시각을 실제 실행 시각으로 대신 쓰지 않는다.

| 번호 | 실제 화면·발표 후보 | 설명·증명 범위 |
| --- | --- | --- |
| 1 | [경보 7개 OK](../../aws/evidence/1130-cloudwatch-seven-alarms-masked.png) | 최신 저장된 경보 상태를 확인한다. 실제 장애 유발이나 모든 임계치 시험 완료를 증명하지 않는다. |
| 2 | [ASG 정상 용량](../../aws/evidence/1130-asg-two-healthy-instances-masked.png) | Min2/Max3/Desired2와 인스턴스2개 InService·Healthy를 보여 준다. 장애 뒤 교체 과정은 별도다. |
| 3 | [CloudWatch 대시보드](../../aws/evidence/1130-cloudwatch-dashboard-masked.png) | 11위젯과 경보·용량·RDS 지표를 보여 준다. 5xx의 데이터 없음 표시를 0건으로 바꾸지 않는다. |
| 4 | [비공개 S3와 CloudFront 배포 경로](../../aws/evidence/1130-cloudfront-s3-access-and-hash-masked.png) | S3 직접403, CloudFront HTTPS200·189525bytes·해시 일치를 확인한다. ALB HTTPS 완료와 구분한다. |
| 5 | [신규 파일 예약 동기화](../../aws/evidence/1130-s3-scheduled-sync-masked.png) | 24초 관측·SHA 일치와 시험 뒤 CronJob 정지를 함께 보여 준다. 상시 운영 재개를 증명하지 않는다. |
| 6 | [월 예산 알림 조건](../../aws/evidence/1130-budget-alert-thresholds-masked.png) | 실제 >$16, 예상 >$20, 실제 >$20의 저장된 조건을 보여 준다. 비용 경보 실제 수신은 별도다. |
| 7 | [실제 비용 보고서](../../aws/evidence/1130-cost-explorer-usage-masked.png) | 11/25~30 표시 총 $34.15·일평균 $5.69·16서비스를 확인한다. 적용 필터1개 종류·선택값과 최종 청구액은 미확인이다. |
| 8 | [RDS PITR Available 관측](../../aws/evidence/1130-rds-restore-duration-masked.png) | 12:42:28~12:55:03 KST의 12분35초를 확인한다. 복원 요청 제출 시각 또는 전체 서비스 RTO와 구분한다. |
| 9 | [S3 버전 복구 무결성](../../aws/evidence/1130-s3-version-recovery-masked.png) | 삭제 마커 제거 뒤 SHA 일치·cmp 성공을 확인한다. 전체 버킷 복구나 복구 시간 시험은 아니다. |

기존 [Slack ALARM·OK](../../server/evidence/2026-11-30/1130-08-slack-cloudwatch-alarm-ok-masked.png)와 [Redis 구성](../../cicd/evidence/2026-11-30/redis/1130-01-elasticache-masked.png)은 중복 저장하지 않고 연결한다. 강찬영의 Redis·배포 시험, 이준호의 SNS/Amazon Q 구성·수신 결과는 팀 공동 연동 성과로 구분한다. 실제 워커 장애 복구, ALB HTTPS, 비용 경보 수신과 Redis 운영 전환은 완료 성과로 제시하지 않는다.

## DAY4 AWS 발표 후보 (12/01)

[실제 요청 294건](../../aws/verification/1201-worker-https.csv) · [노드 교체 시각](../../aws/verification/1201-worker-nodes.log) · [Descheduler 퇴거 발췌](../../aws/verification/1201-descheduler-excerpts.log) · [상세 범위](../../aws/operations/1201-https-worker-descheduler.md). 계획 drain 후 ASG 교체와 표본 내 실패0, 각 슬롯 1개 퇴거와 균등 분산을 설명한다. 후속 화면 시작 마커 12:38:32를 노드 로그와 대조하여 신규 Ready 38초/기존 제거 95초 확인. 초기 PR53/54 당시 이미지 미게시였으나, 아래 후속 보완에서 실제 원본14장을 확보·마스킹해 연결했다. 실제 화면을 대체 생성하지 않았다.


### 12/01 DAY4 AWS 실제 캡처 14장 — 이우빈

[WORKLOG](../../aws/WORKLOG.md) · [원본 이름·업로드 시각·수집 한계](../../aws/verification/1201-source-index.md). TLS 구성, 통제된 워커 교체, PDB/Descheduler 재분산은 각각 관찰 범위에 맞춰 발표한다. 38초는 신규 Ready 관측, 95초는 기존 노드 목록 제외 관측이며 서비스 RTO가 아니다. HTTPS 전환/롤백과 실제 Ansible 주체 권한은 후속 검증 대상이다.

| 번호 | 실제 화면 | 확인점·증명 범위 |
| --- | --- | --- |
| 1 | [ACM 인증서 발급됨, RSA 2048](../../aws/evidence/1201-acm-issued-masked.png) | 갱신 화면 2026-12-01 11:55:13 KST. 당시 사용 중 아니요. 이 화면만으로 ALB 연결은 입증하지 않음. |
| 2 | [HTTP 301 → HTTPS 200, OpenSSL 호스트명 및 인증서 검증 성공](../../aws/evidence/1201-alb-https-redirect-tls-masked.png) | 2026-12-01 03:15:54–03:16:07 UTC HTTP 헤더. Verify return code: 0 (ok). 단일 시점 결과. |
| 3 | [ASG Unhealthy 교체 요청 수락](../../aws/evidence/1201-asg-replacement-request-masked.png) | START_TIME 2026-12-01T03:38:32Z. 사전 cordon 후 Unhealthy를 지정한 통제 실험이며 자연 장애가 아님. |
| 4 | [교체 신규 노드 NotReady → Ready 시각](../../aws/evidence/1201-worker-new-node-ready-masked.png) | 03:38:59/03:39:05 NotReady, 03:39:10Z Ready. 명령 직전 START_TIME 03:38:32Z와 비교하면 38초. 기존 노드 행도 보존. |
| 5 | [교체 후 노드 2 Ready, Blue/Green 2/2, HTTPS 엔드포인트 200](../../aws/evidence/1201-worker-final-ready-https-masked.png) | 03:47:04Z 두 경로 헤더. 쿠키와 실제 관리 주소를 제거. |
| 6 | [ASG Desired 2, 2a/2c 각각 InService/Healthy](../../aws/evidence/1201-asg-two-healthy-masked.png) | 화면 내 자체 시각이 없어 95초 계산의 단독 근거로 사용하지 않음. |
| 7 | [PDB 두 개 원문 YAML, server dry-run, 실제 생성 및 조회](../../aws/evidence/1201-pdb-created-masked.png) | 각 슬롯 minAvailable 1, allowedDisruptions 1. Descheduler 설치 증거는 이 화면에 없음. |
| 8 | [성공 예약 Job 세 개에서 totalEvicted=0/evictionRequests=0](../../aws/evidence/1201-descheduler-three-runs-masked.png) | 06:00, 06:05, 06:15 UTC 로그. 연속 세 번 5분 간격 실행으로 표현하지 않음. |
| 9 | [슬롯별 두 AZ 분산, Blue/Green 각 2/2, PDB와 HTTPS 200](../../aws/evidence/1201-final-topology-pdb-https-masked.png) | 각 슬롯 두 Pod의 ZONE/READY, PDB minAvailable 1/allowedDisruptions 1. 운영 전체 기간 무중단 의미는 아님. |
| 10 | [Descheduler CronJob 운영 설정 조회](../../aws/evidence/1201-descheduler-schedule-masked.png) | Forbid, --dry-run=false, */5 * * * *, Asia/Seoul, suspend False, ACTIVE 0. |
| 11 | [Blue/Green 대상 그룹 각각 target 두 개 healthy](../../aws/evidence/1201-final-target-groups-healthy-masked.png) | 실제 Target IP를 마스킹. 조회 시점의 상태이며 장기 가용성은 보장하지 않음. |
| 12 | [Green/Blue 분산 복구 테스트에서 실제 Pod 퇴거 각 1개](../../aws/evidence/1201-descheduler-blue-green-evictions-masked.png) | Green 05:37:32Z, Blue 05:45:45Z, RemovePodsViolatingTopologySpreadConstraint, totalEvicted=1. 예약 정상 실행 무퇴거 결과와 구분. |
| 13 | [drain server dry-run이 EFS CSI emptyDir 때문에 차단됨](../../aws/evidence/1201-drain-dry-run-blocked-masked.png) | 실제 drain 성공이 아님. --delete-emptydir-data가 필요하다는 오류만 관찰. 명령은 --dry-run=server. |
| 14 | [로컬 결함 주입 HTTP 500을 검사기가 감지](../../aws/evidence/1201-local-fault-injection-detected-masked.png) | 루프백 테스트의 CHECKER_EXIT_CODE=1, EXPECTED FAILURE DETECTED. 실제 운영 서비스 장애 또는 배포 실패로 일반화하지 않음. |

## 서버 · 12/02 발표 후보 (이준호)

| 파일 (가린 사본) | 이 화면이 증명하는 것 | 슬라이드 설명 문구 |
| --- | --- | --- |
| [1202-data-down-slack-firing-resolved-masked.png](../../server/evidence/2026-12-02/1202-data-down-slack-firing-resolved-masked.png) | data 서버 수집기 중지 후 슬랙 장애(12:06)·복구(12:21) 알림 | 서버가 멈추면 2~3분 안에 팀 채널로 장애 알림, 돌아오면 복구 알림 |
| [1202-data-node-exporter-stop-start-masked.png](../../server/evidence/2026-12-02/1202-data-node-exporter-stop-start-masked.png) | 시연에서 실제로 실행한 중지·재시작 명령 | DB·첨부는 그대로 두고 수집기만 멈춰 서버 다운 재현 |
| [1202-mgmt-backup-copy-verify-masked.png](../../server/evidence/2026-12-02/1202-mgmt-backup-copy-verify-masked.png) | mgmt 백업 사본 해시 4개 성공·기준 건수 (사본 시점 11/27) | data 가 멈춰도 mgmt 사본으로 복구 가능 |
| [1202-aws-contact-form-masked.png](../../server/evidence/2026-12-02/1202-aws-contact-form-masked.png) | AWS 운영 사이트 문의 접수 | 클라우드로 옮긴 사이트의 문의도 접수 |
| [1202-aws-contact-slack-masked.png](../../server/evidence/2026-12-02/1202-aws-contact-slack-masked.png) | 같은 문의가 팀 슬랙으로 도착 | 문의는 DB 저장 후 팀 슬랙으로 알림 |

부하 개선 전후(503 4,618 → 0)는 CI/CD 측정 결과이므로 [cicd/verification/1202-performance-final.md](../../cicd/verification/1202-performance-final.md)를 그대로 인용한다.



## 12/02 DAY5 AWS 발표 후보 — 이우빈

핵심 메시지는 실제Ansible최소권한인계→HTTPS공동전환/복귀검증, DB/CPU지표에근거한성능한계설명, 비용리포트와예산경보의실제수신, EFS/S3단일객체무결성이다. 팀의부하시험/배포는강찬영, 앱Redis/HikariCP개선은이준호, AWS지표/DB한도/CPU/권한·저장소관찰은이우빈으로구분한다.

[상세WORKLOG](../../aws/WORKLOG.md) · [원본/시각/한계](../../aws/verification/1202-source-index.md) · [신규21캡처색인](../../aws/evidence/1202-evidence-index.md).

| 번호 | 실제 화면·후보 | 설명·증명 범위 |
| --- | --- | --- |
| 1 | [Ansible EC2의 STS assumed-role과 notice Pod 4개 Running 확인](../../aws/evidence/1202-ansible-sts-pods-masked.png) | smoke-ansible-role 주체와 시점별 4개 Pod 1/1 Running·재시작 0. 다른 API의 권한이나 이후 배포까지 증명하지 않음. |
| 2 | [Ansible 실행 주체에서 Kubernetes 최소 권한 허용 7건·차단 3건 확인](../../aws/evidence/1202-ansible-rbac-allow7-deny3-masked.png) | CronJob 개별 get/patch, Job get/list/watch, PDB get/list yes. CronJob 전체 patch·개별 delete·Job create no. 명시된 요청만 검증. |
| 3 | [Descheduler 실제 실행 옵션·완료 Job·PDB 상태 확인](../../aws/evidence/1202-descheduler-jobs-pdb-masked.png) | CronJob */5·Asia/Seoul·Suspend False, dry-run=false, Job 3개 Complete 1/1, 두 PDB minAvailable1/allowedDisruptions1. 장애 복구 실험 자체를 증명하지 않음. |
| 4 | [RequestedRegion 문맥을 넣은 HTTPS Listener ModifyListener IAM 시뮬레이션](../../aws/evidence/1202-iam-https-listener-allowed-masked.png) | elasticloadbalancing:ModifyListener allowed와 MissingContextValues=[]. IAM 정책 시뮬레이션이며 실제 리스너 변경 실행 결과가 아님. 포트 매핑은 앞선 002142 원본과 대조. |
| 5 | [HTTP Listener의 ModifyListener 차단 시뮬레이션](../../aws/evidence/1202-iam-http-listener-denied-masked.png) | HTTP 대상 implicitDeny와 MissingContextValues=[]. 정책 시뮬레이션 결과로서 실제 변경 요청 실패까지 증명하지 않음. 포트 매핑은 앞선 002142 원본과 대조. |
| 6 | [Webhook 값을 출력하지 않고 Kubernetes Secret 생성](../../aws/evidence/1202-slack-secret-created-masked.png) | read -s와 임시파일을 사용한 Secret 생성 및 Opaque/data1 확인. 값은 화면에 나타나지 않음. Secret 데이터 원문은 저장하지 않음. |
| 7 | [Blue/Green 모두 Secret 참조와 실행 컨테이너 환경 변수 존재 확인](../../aws/evidence/1202-slack-env-blue-green-masked.png) | 두 Deployment 2/2, 네 Pod 1/1 Running·재시작0, SLACK_WEBHOOK_URL→smoke-slack/SLACK_WEBHOOK_URL, 네 컨테이너 값 존재 OK. 알림 전송 기능 전체 성공과는 구분. |
| 8 | [Pod에서 Slack 도메인 outbound와 공개 앱 health/notices 응답 확인](../../aws/evidence/1202-slack-egress-public-health-masked.png) | hooks.slack.com 루트 HTTP302와 공개 /health·/notices HTTP200. Webhook 실제 메시지 수신이나 부하 시험 성공을 증명하지 않음. |
| 9 | [비용 리포트 Lambda 수동 테스트 및 Slack HTTP200](../../aws/evidence/1202-lambda-cost-manual-success-masked.png) | Test Event Succeeded, ok=true/slack_status200/ce_pages1, total80.24/support29.97. 정기 Scheduler 자동 실행 성공이 아님. 11:15 확보 ZIP과 최종 실행 코드의 버전 차이는 별도 명시. |
| 10 | [비용 리포트 Scheduler 활성 상태와 반복 주기 확인](../../aws/evidence/1202-cost-scheduler-enabled-masked.png) | smoke-cost-report-4h 활성, rate(4 hours), Asia/Seoul, 생성 12:06:01KST. 자동 트리거의 실행 성공·재시도·DLQ 검증은 이 화면으로 확인 불가. |
| 11 | [AWS Budgets 알림 세 종류의 SNS 구독 확인](../../aws/evidence/1202-budgets-sns-three-notifications-masked.png) | ACTUAL80%, FORECASTED100%, ACTUAL100% 각각 SNS smoke-alerts 등록 조회. 세 종류 모두 실제 발생했다고 뜻하지 않음. |
| 12 | [실제 AWS Budgets Slack 알림 수신](../../aws/evidence/1202-budgets-slack-alert-received-masked.png) | 12:14 Slack Amazon Q 메시지: 예산20USD/알림임계16USD/실제33.52USD. 예산 조정·자동 비용 절감·환불은 증명하지 않음. |
| 13 | [지원 요금 분리 후 실제 수신한 비용 Slack 메시지](../../aws/evidence/1202-cost-report-slack-corrected-masked.png) | 12:06KST 메시지: 누적80.24/Support29.97/제외비용50.27/평균6.28/설정크레딧160/추정잔여79.76USD. Cost Explorer 기반 추정으로 실제 크레딧 잔액이나 환불 확정이 아님. |
| 14 | [MariaDB 실제 SQL로 연결 제한과 누적 상태 조회](../../aws/evidence/1202-rds-sql-limits-counters-masked.png) | MariaDB10.11.19, max_connections30, max_user_connections0, connect_timeout10, wait_timeout28800. 누적 Aborted_connects4732/Connection_errors_max_connections2500/Max_used_connections33, 현재 Threads_connected3/Threads_running1. 특정 시험 구간의 증가량·원인으로 단정하지 않음. |
| 15 | [SQL UTC 측정 시각과 연결 누적값 보존](../../aws/evidence/1202-rds-sql-measured-at-masked.png) | 2026-12-02 03:47:56UTC, Connections412811·Threads_connected3, 오류누적2500/4732. 누적 집계의 시각 보완용이며 부하 구간 delta는 아님. |
| 16 | [RDS 자동 백업 보존과 사용 가능한 스냅샷 확인](../../aws/evidence/1202-rds-backups-snapshots-masked.png) | 자동 백업 활성화1Day, 최근 복원 가능 시각12/2 14:05KST, 자동 스냅샷3개 사용 가능. 실제 복원 리허설 성공·Multi-AZ는 이 화면으로 증명하지 않음. |
| 17 | [Redis 실제 엔진·노드 수와 HA 미구현 상태 확인](../../aws/evidence/1202-redis-single-node-ha-disabled-masked.png) | Redis7.1.0/cache.t3.micro/Available/샤드1·노드1, 다중AZ·자동장애조치 비활성화, 전송·저장암호화 활성화. Redis HA 완성으로 기록하지 않음. |
| 18 | [Blue/Green에서 동일 EFS 테스트 파일과 SHA256 확인](../../aws/evidence/1202-efs-blue-green-sha256-masked.png) | 두 Deployment 실행 컨테이너가 같은37byte 문자열 파일을 읽고 동일 SHA256. S3/CloudFront는 후속 검증 이미지와 연결하며 동기화 예약 실행까지 의미하지 않음. |
| 19 | [EFS→S3 단발 검증 Job 완료와 정기 CronJob 중지 상태](../../aws/evidence/1202-s3-oneoff-job-cron-suspended-masked.png) | smoke-s3-sync-role 인계, 지정 테스트 파일 upload, Job Complete1/1·23s, 기존 CronJob Suspend=True. CronJob 재개/자동실행 성공을 주장하지 않음. |
| 20 | [S3 직접 접근 차단과 CloudFront 콘텐츠 동일성 확인](../../aws/evidence/1202-s3-private-cloudfront-sha256-masked.png) | S3 직접HTTP403·CloudFrontHTTP200, 37byte 테스트 문자열과 EFS 동일 SHA256. 이 단일 객체에 대한 경로/무결성 검증. |
| 21 | [S3 테스트 객체 삭제 후 올바른 리전으로 목록 재조회](../../aws/evidence/1202-storage-test-object-cleanup-masked.png) | 객체 삭제 후 초기 KeyCount None과 명시 리전·no-paginate 재조회 KeyCount0 모두 보존. CloudFront 캐시 무효화나 모든 데이터 정리를 뜻하지 않음. |

팀의 [성능32캡처](../../cicd/evidence/1202-afternoon-screenshot-index.md)와 [문의#13실제수신](../../server/evidence/2026-12-02/1202-aws-contact-slack-masked.png)은기존경로를재사용한다. 698건은세시험합계,1500VU는단기캐시경로조건의PASS,2000VU는FAIL,CPU7.46%는333초누적기간비율이다. AWS8/8은대표구축이정표점수이며전체NFR완료로발표하지않는다. 후속 제공 v3 코드 전문은 추가 확보했으며 실행 화면과 부합한다. 실제 배포본 동일성·자동스케줄 실행은 미확인으로 표시한다.



## AWS · 12/02 예약 PR #68 발표 후보 (이력)

| 자료 | 발표에 사용할 확인 범위 |
| --- | --- |
| [실제 HTTPS 팀 로그](../../cicd/verification/1202-final-release.md) | 3시험 698/698, 실제 443 전환·합성 실패 자동 복귀 |
| [RDS CloudWatch 팀 마스킹 화면](../../cicd/evidence/2026-12-02-performance/02-cloudwatch-rds-masked.webp) | 최종 부하 연결 관측, 초기 37은 AWS CLI 발췌와 비교 |
| [AWS 지표 원문 발췌](../../aws/verification/1202-cloudwatch-metrics.log) | 11:30~12:05 초기 장애 구간의 실제 수치 |
| [DAY5 캡처 출처 색인](../../aws/verification/1202-source-index.md) | ZIP에서 확인한 EFS/CloudFront/비용·부하 화면 및 증명 한계. 예약 게시 당시 새 이미지 미게시; 후속21장 보완 |

## 12/03 DAY6 AWS 발표 구성 및 검토 — 이우빈

[발표 검토·장별 근거와 확인 한계](../../aws/operations/1203-presentation-review.md). 발표 연습본은 표지와 본문 AWS-01~09, 질의응답 상세 9개, 권장 7분30초다. 원본 PDF/ZIP 및 개별 슬라이드 PNG는 신규 AWS 증빙으로 올리지 않고 기존 마스킹 화면과 로그를 재사용한다. AWS-08은 CloudWatch 감시·경보 중심, Slack 수신·전달은 팀 공통 발표로 분리한다. 11/27 원본 대조, 12/01 통제된 워커 교체·재분산, 11/30 DB/S3 복원, 12/02 단발 공유 파일 및 공동 배포 검증은 각각 기존 실행일의 결과다. 발표 범위 변경으로 공용 요구사항·타인 기록·점수를 변경하지 않는다.

## 12/04 DAY7 합본·시연 준비 — 이우빈

[장면별 계획과 기존 근거](../../aws/operations/1204-demo-preparation.md): 93장 합본 AWS 35~46 및 12개 담당 장면 계획. W03은 [12/03 공개 다운로드 실제 화면 전사](../../aws/operations/1203-public-download-recheck.md), W07은 [기존 워커·Pod 재배치](../../aws/operations/1201-worker-and-descheduler.md), W09는 [CloudWatch 감시](../../aws/operations/1130-monitoring-and-budget.md), W12는 [AWS 성능 지표](../../aws/operations/1202-performance-and-cpu.md) 연결. 촬영 완료의 새 증거는 아니며 공개 검수 전 원본 영상·PPT·PDF·캡처는 게시하지 않는다.

## 12/05 개인 시연 합본 — 이우빈 (12/06 회수)

[115초 합본 장면·검증 한계](../../aws/operations/1205-demo-final-review.md) 및 [파일 비교 실제 결과 표시줄](../../aws/evidence/1205-demo-download-hash-status-masked.png). 12/05 후속 화면은 원래 작업일로 보완하고, 12/01 워커·11/27 이관 등은 과거 실측과 구분한다. 원본 영상은 공개 검수 전 게시하지 않는다.

## 12/07 최종 발표용 89장 버전 — 이우빈

[발표 원고·출처 대조](../../aws/operations/1207-closeout-and-presentation.md#4-최종-발표-자료-및-기존-실측-연결) · [발표 사이트 원본](../showcase.html) · [PR #83](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/83). PPT 탐색 창 33~50 및 70~71 담당, 약 8분(영상 160초 계획). 46~47은 기존 워커 교체와 재분산의 측정 범위를 구별하고, 70~71은 AWS 알림·비용 수신과 예약 설정을 구분한다. 93장 제출본/115초 개인 영상은 이전 별도 산출물이며 신규 실행 증거가 아니다. 공개 검수 전 PPT/영상 원본 미게시.
