# AWS 클라우드

![이우빈 · AWS 클라우드 · 이관](../docs/images/role-aws.svg)

**담당자 메일**　[woobin6318@gmail.com](mailto:woobin6318@gmail.com)　·　[프로젝트 홈](../README.md)　·　[요구사항](../docs/requirements/README.md)

두 가용 영역의 서비스 운영 기반을 만들고 데이터 이관과 장애 복구를 검증한다.

| 작업 위치 | 올릴 내용 |
| --- | --- |
| [infrastructure/](infrastructure/) | VPC·EKS·ALB, IAM·보안 그룹 및 대상 그룹 구성 |
| [migration/](migration/) | RDS·S3 이관 절차와 원본 대조 결과 |
| [operations/](operations/) | 전환·복귀 스크립트, 복구 시간과 실제 비용 기록 |

## 2026-12-07 — 종료 정리 및 최종 발표

[종료 정리·발표 대조](operations/1207-closeout-and-presentation.md) · [실제 삭제 전 출력 발췌](verification/1207-cleanup-preflight-observed.log) · [공동 일지](../docs/daily/1207.md). 실제 사용자 첨부에서 Terraform 작업 디렉터리 및 Helm lock 오류, Ansible destroy 계획, 삭제 전 EKS 2 Ready·TGB 2·PV/PVC Bound·예약 작업 정지를 확인했다. 후속 사용자 CLI 결과의 검색 요약은 주요 자원 없음·기본 VPC 잔존이나 최종 출력 전문은 미확보. Support 예외 해지 요청 제출, 최종 승인/청구 미확인. 89장 발표본 및 [PR #83](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/83) 원고 반영을 대조했다. 아래 구축/실측 내용은 과거 결과로 보존하며 현재 가동을 뜻하지 않는다. 공식 구축 이정표 8/8 유지.

## 2026-12-05 — 개인 시연 합본 및 공개 첨부 재확인 (12/06 회수)

[시연 원본 분석·화면 전사](operations/1205-demo-final-review.md) · [공동 일지](../docs/daily/1205.md). 115초 합본 실제 파일 확인, 두 AZ 앱 서브넷과 Blue/Green 각 READY 2/2 표시, 과거 재분산·이관 기록 활용, 12/05 23:53:28 파일 크기·SHA-256 일치 화면 확인. 신규 AWS 구축이나 운영 전환 실적 아님. 기존 8/8 유지.

![12/05 첨부파일 비교 결과 표시줄](evidence/1205-demo-download-hash-status-masked.png)

## 2026-12-04 DAY 7 — 합본 및 시연 영상 준비

[장면별 근거](operations/1204-demo-preparation.md) · [공동 일지](../docs/daily/1204.md). 팀 합본 93장의 AWS 35~46 및 담당 12장면 계획을 확인했다. 신규 AWS 실행·실제 촬영 완료 미확인, 기존 8/8 유지. [12/03 저녁 공개 다운로드 재검증](operations/1203-public-download-recheck.md)은 실제 화면을 회수해 원래 날짜로 보완했다(189,525 bytes 및 원본 SHA-256 일치). 신규 마스킹 이미지 게시 없음.

## 2026-12-03 DAY 6 — 발표 자료 구성·검토

[발표 검토 및 기존 실측 근거 연결](operations/1203-presentation-review.md) · [공동 일지](../docs/daily/1203.md). 본문 AWS-01~09, 질의응답 상세 9개, 권장 7분30초 발표 연습 자료를 확인했다. Slack 전달·수신은 팀 공통 발표 항목으로 분리하되 기존 비용·알림 검증 기록은 유지한다. 이번 수집에서 당일 신규 AWS 실행은 확인되지 않았으며 공식 점수는 기존 8/8 유지(새 가산 없음). 기존 마스킹 증빙을 재사용하고 보안 검수되지 않은 발표 원본은 게시하지 않는다. 아래는 최신 **인프라 실측**인 DAY5 기록이다.

## 최신 현황 — 2026-12-02 DAY 5

[작업일지](WORKLOG.md) · [권한·HTTPS·문의](infrastructure/1202-permissions-and-release.md) · [성능·CPU](operations/1202-performance-and-cpu.md) · [비용 알림](operations/1202-cost-monitoring.md) · [스토리지·백업](operations/1202-storage-and-recovery.md) · [출처·시각](verification/1202-source-index.md)

| 항목 | 최신 확인 결과 | 남은 범위 |
| --- | --- | --- |
| 실제 Ansible·IAM | RBAC yes7/no3, 443 allowed/80 implicitDeny·context누락없음 | 개인 임시 정책 회수·최종운영소스 |
| HTTPS 공동 검증 | 실제 전환·복귀2회 및 신규배포1회, 698/698 HTTP200. guard suspend/복원 | 강제종료·복원실패 시나리오, 전체 준비구간 가용성 |
| AWS 지표·성능 | CloudWatch461행, SQL연결한도30, CPU333초. 팀최종1000/1500VU PASS·2000VU FAIL | 첨부/캐시우회부하·응답미수신 원인·장기운영성능 |
| 비용·알림 | Lambda수동Slack성공, Scheduler4h활성. Budgets ACTUAL80% Slack수신. 문의#13수신은 서버PR67공동근거 | Scheduler 자동실행·v3 배포본 동일성·지원 요금 처리 |
| 스토리지·백업 | EFS양슬롯SHA·단발Job23초·S3직접403/CloudFront200·테스트객체정리. RDS백업1일·snapshot3개 | 정기동기화중지 유지, Redis단일노드·HA비활성 |

**AWS 대표 구축 이정표 8/8점(100%) 판정**: AWS1=2, AWS2=2, AWS3=2, AWS4=2. DAY4의7/8에서 현재HTTPS443전환·복귀 실증을 연결한 예약 PR #68이 AWS2를1점 보완했다. 이번 실제 캡처·원문 추가는8/8을 유지하며 중복 가산하지 않는다. [기존산식·판정근거](../docs/progress/1202-aws-evidence-audit.md) · [최신공식집계](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1). 전체 요구사항·운영 준비가 모두 끝났다는 의미는 아니다. CI/CD·서버의 구현/시험은 공동근거로 연결하며 개인실적으로 합산하지 않는다.

### DAY5 대표 화면

![실제 Ansible 권한 허용7·차단3](evidence/1202-ansible-rbac-allow7-deny3-masked.png)

![Budgets 실제 예산 경보 Slack 수신](evidence/1202-budgets-slack-alert-received-masked.png)

신규 실제 마스킹 **21장**, 기존42장 보존으로 AWS63장이다. [번호별 확인점·원본시각](evidence/1202-evidence-index.md) · [발표후보](../docs/presentation/README.md). CloudWatch 지표461행과 초기 Lambda 원문, 후속 제공 [v3 원문](operations/cost-report/latest-available-v3/README.md)을 추가했다. 팀 성능32캡처·문의수신은 재사용한다. v3의 로그·계산은 실제 화면과 부합하지만 AWS 배포 패키지와 바이트 동일성은 확인하지 않았다.

### 다음 작업 — DAY5 기준

1. Scheduler 실제 자동실행·v3 배포본 대조와 비용 처리 결과를 연결한다.
2. 2000VU응답미수신과 첨부/캐시우회 NFR-05를 별도로 검증한다.
3. 개인IAM회수·운영설정영속화·guard강제종료복원, RedisHA·정기동기화 운영방침을 합의한다.

## 12/02 예약 게시 이력 — PR #68

아래는 17:27:33 KST 병합된 [PR #68](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/68)의 수집 당시 기록이다. 이미지 미게시·자료 미확보는 맨 위 후속 보완에서 갱신했다.

[DAY5 작업일지](WORKLOG.md) · [운영 검증 상세](operations/1202-load-cost-and-https.md) · [실제 CloudWatch 발췌](verification/1202-cloudwatch-metrics.log) · [출처 색인](verification/1202-source-index.md).

| 항목 | 확인 결과 | 남은 범위 |
| --- | --- | --- |
| HTTPS·전환·복귀 | 실제 443의 세 시험 698/698 HTTP200/PASS, 두 합성 실패 자동 복귀 및 신규 전환 | 비예고 장애·전체 기간 SLA 아님 |
| 배포 가드 | 실제 Ansible RBAC 7/7·3/3 및 guard suspend/restore 성공(팀 검증) | 강제 종료 복구·IAM 80 정책 원문 |
| 고부하 | 1,000 VU 503 4,618→0, P95 1,550→200.73ms; 1,500 PASS, 2,000 FAIL. AWS 지표와 팀 결과 대조 | 초기 Pod 지연·status0 원인, 원시 JSON, 지속 용량 |
| 저장소 | 별도 EFS 시험 파일 Blue/Green 및 CloudFront SHA 일치, S3 직접403 | 예약 재개·최종 운영 설정 |
| 비용 | 12:06 Slack 비용 리포트 수신, CE 크레딧/환불 제외 | Scheduler 실제 호출 구분, 지원 환불·임시 IAM |

AWS2의 기존 구현과 실제 443 전환·복귀 근거를 함께 등록한다. 기존 AWS1/3/4 및 타 파트의 기록·공식 산정 기준은 보존한다. 병합 후 공식 집계는 [Issue #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)에서 확인한다.

대표 기존 팀 실측: [HTTPS 전환/롤백](../cicd/verification/1202-final-release.md), [CloudWatch RDS 화면](../cicd/evidence/2026-12-02-performance/02-cloudwatch-rds-masked.webp), [전체 성능 화면 색인](../cicd/evidence/1202-afternoon-screenshot-index.md). 새 AWS 이미지 파일은 미게시; 실제 원본 대조 범위는 색인 참조.

## 이전 현황 — 2026-12-01 DAY 4

[작업일지](WORKLOG.md) · [DAY4 전체 경과](operations/1201-https-worker-descheduler.md) · [HTTPS·권한](infrastructure/1201-https-and-rbac.md) · [워커·Descheduler 상세](operations/1201-worker-and-descheduler.md) · [원본·시각 색인](verification/1201-source-index.md)

| 항목 | 확인한 결과 | 남은 범위 |
| --- | --- | --- |
| HTTPS | ACM 발급, HTTP 301 → HTTPS 200, OpenSSL 호스트명/인증서 검증 0, 팀 Ansible/Jenkins VERIFY 성공 | 현재 HTTPS 443 실제 전환·자동 복귀 |
| 워커 교체 | 사전에 앱을 비운 노드를 ASG Unhealthy로 교체. 시작 마커 기준 신규 Ready 38초·기존 노드 목록 제외 95초, HTTPS 294/294 | CSV는 기존 노드 목록 제외 10초 전에 종료. 비예고 활성 앱 노드 손실·전체 구간 무중단과 구분 |
| PDB·Descheduler | chart 0.37.0, Green/Blue 수동 시험 각 1개 eviction, 후속 각 2/2·슬롯별 2AZ, PDB 1, 5분 예약 | 최종 values 전문, CI/CD 공유 lock·suspend 복원 연동 |
| 권한·오류 | 그룹 impersonation 7/7·3/3, IAM 443 allowed 및 80 지역 context 누락; 오전 오류와 복구 경과 보존 | 실제 Ansible 주체·IAM 재검증, 임시 권한 회수·Metrics API |

예약 게시 [PR #53](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/53)·[PR #54](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/54) 이후 **공식 AWS 7/8점(87.5%)**을 유지한다. AWS1=2, AWS2=1, AWS3=2, AWS4=2다. 이번 보완은 실제 캡처 14장·상세 원문·시험 조건을 연결하며 점수를 중복 가산하지 않는다. [판정 근거](../docs/progress/1201-aws-evidence-audit.md) · [최신 공식 집계](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1).

### DAY4 대표 화면

![HTTP 301·HTTPS 200와 TLS 검증](evidence/1201-alb-https-redirect-tls-masked.png)

![후속 두 AZ 분산·PDB·HTTPS 확인](evidence/1201-final-topology-pdb-https-masked.png)

실제 원본에서 민감정보를 제거한 **신규 14장**을 추가했다. 이전 AWS 28장은 보존해 총 42장이다. 전체 번호·목적·한계와 출처는 [WORKLOG](WORKLOG.md), [색인](verification/1201-source-index.md), [발표 후보](../docs/presentation/README.md)에 연결했다. 워커 교체와 이후 Descheduler 수동 시험·예약 조회는 서로 다른 검증 단계다.

### 다음 작업 — DAY4 기준

1. 실제 Ansible 주체의 RBAC와 IAM 지역 context를 재검증하고 CI/CD 공유 lock·CronJob suspend 복원을 연결한다.
2. HTTPS 443의 실제 버전 전환·자동 롤백을 연속 요청·버전 응답으로 확인한다.
3. 최종 운영 values/RBAC 원문, 개인 임시 정책 회수, Metrics API·비용·FILE_BASE_URL·Redis 운영 인계를 보완한다.

## 이전 현황 — 2026-11-30 DAY 3

[DAY3 상세 작업일지](WORKLOG.md) · [CloudFront·접근·권한](infrastructure/1130-cloudfront-and-access.md) · [동기화·복구](migration/1130-sync-cloudfront-recovery.md) · [모니터링·비용](operations/1130-monitoring-and-budget.md) · [원본·시각·근거 색인](verification/1130-day3-evidence.md) · [화면 공개용 발췌](verification/1130-observed-results.log)

| 작업 | 실제 확인한 DAY3 결과 | 남은 범위 |
| --- | --- | --- |
| EKS·가용성 기반 | 두 AZ 노드 2 Ready, Blue/Green 각 2/2 Ready, ASG min2/max3/desired2·2 Healthy | 실제 워커 중단·교체 시간과 연속 요청 시험, PDB 합의 |
| EFS→S3 예약 동기화 | 신규 파일의 예약 실행·24초 관측·SHA 일치. 시험 뒤 suspend=True·active0 | 상시 운영 재개 여부와 시험 파일 정리 확인 |
| CloudFront·S3 접근 | OAC sigv4/always, 최신 Deployed. S3 직접403·CloudFront HTTPS200·189525bytes·동일SHA, Miss→Hit→Hit | ALB 서비스 HTTPS·ACM과 FILE_BASE_URL 적용은 별도 |
| 데이터 복구 | RDS PITR 시험 DB Available 관측 12분35초, TLS 접속·15/2/6 및 digest 확인. S3 버전 복구 PASS | 12분35초는 전체 서비스 RTO 아님. DB 두 조회는 모두 복원 DB이며 운영 DB 전체 대조가 아님 |
| 운영 알림 | CloudWatch 경보7개·대시보드11위젯. 15:04 ALARM/OK SNS action과 팀원 Slack 수신 대조 | 실제 장애 임계치 시험과 Budgets 경보 실제 수신은 별도 |
| 비용 | 월 예산 $20, 실제 >$16 / 예상 >$20 / 실제 >$20. 11/25~30 Cost Explorer 표시 총 $34.15 | Budgets $0과 차이의 원인·조건 대조, 비용 경보 수신 미확인 |
| Redis·권한 인계 | Redis7.1 단일 노드·TLS required. Ansible 임시 exec 권한 회수 뒤 지정 권한 no 확인 | CI/CD 후보 시험은 팀원 실적. 개인 IAM 임시 정책 회수·Terraform 역할 AdministratorAccess 정리 미확인 |

**DAY3 당시 공식 main 진행률은 AWS 6/8점(75%)**이었다. [PR #48](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/48)이 17:28 KST 병합됐고, main `32f5766`의 자동 집계에서 확인했다. AWS1=2, AWS2=1, AWS3=2, AWS4=1이며 이번 실제 캡처·상세 기록 보완은 점수를 추가로 올리지 않는다. [판정 근거](../docs/progress/1130-aws-evidence-audit.md) · [최신 공식 집계](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1).

팀원 결과는 [실제 JSP 전환·복귀](../cicd/verification/1130-jsp-live-rollback.md), [전체 CI/CD 연쇄](../cicd/verification/1130-full-cicd-auto-release.md), [Redis 후보 OFF/ON·FALLBACK](../cicd/verification/1130-redis-live-candidate.md), [Slack 실제 수신](../server/verification/1130-slack-alert-check.md)을 연결한다. Blue 운영 유지·Green Redis ON 후보 상태이며 Redis 운영 전환·정식 성능 개선율은 미확인이다.

### DAY3 대표 화면

![CloudFront HTTPS200·S3 직접403·첨부 해시 대조](evidence/1130-cloudfront-s3-access-and-hash-masked.png)

![실제 CloudWatch 경보·지표 대시보드](evidence/1130-cloudwatch-dashboard-masked.png)

실제 원본의 민감 영역을 제거한 **신규9장**을 추가했다. 기존 AWS19장은 보존해 총28장이며, Redis·Slack은 이미 공개된 팀원 캡처를 재사용한다. 번호·업로드 시각·증명 범위는 [작업일지](WORKLOG.md)와 [발표 자료](../docs/presentation/README.md)에 있다.

### 다음 작업 — DAY3 기준

1. ALB 도메인·ACM·HTTPS 및 FILE_BASE_URL 적용 범위를 CI/CD와 확정한다.
2. 워커 한 대 중단 중 공지 요청 실패·회복과 ASG 대체 준비 시간을 같은 시험으로 수집한다.
3. 비용 보고서와 예산의 기간·필터·비용 기준을 맞추고 Budgets 경보 실제 수신을 확인한다.
4. Redis 시험의 개인 IAM 임시 권한 회수, Terraform 역할 권한 축소와 CronJob 운영 재개 여부를 합의한다.

## 이전 현황 — 2026-11-27 DAY 2 / 11-28 재조회 보완

[상세 작업일지](WORKLOG.md) · [EKS·접근·Controller](infrastructure/1127-eks-access-and-controller.md) · [콘솔 구성](infrastructure/1127-console-configuration.md) · [RDS·EFS·S3 대조](migration/1127-source-and-target-evidence.md) · [운영 인계](operations/1127-sync-and-handoff.md) · [사용자 실행 발췌](verification/1127-recovered-user-results.log) · [인계 Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)

| 작업 | 확인한 DAY2 결과 | 근거·남은 범위 |
| --- | --- | --- |
| EKS·접근 인계 | 노드 2개 Ready, 각각 2a·2c. 접근 그룹 불일치 후 일치 확인. 팀 Ansible private API·notice 권한 검증 | 09:17:41·09:18:59 사용자 회수 + 팀 오전 로그. 실제 Terraform/IAM/RBAC 원문 전문은 미확보 |
| ALB·Blue/Green | chart3.6.2 Helm 설치 deployed, 대상 그룹 각각 Healthy2, HTTP80 Blue100/Green0, 정적 test-v2 응답 | HTTPS·인증서·실제 LBC 이미지 버전은 추가 필요. 전환/복귀는 팀 CI/CD 로그로 구분 |
| RDS 데이터 | 복원·스키마 적용 exit0, RDS10.11.19, 공지14/첨부1/문의6 및 비교 digest가 실제 원본과 일치 | 16:19:48 사용자 실행 회수 + 인계 원본 대조. 업무 앱 통합은 별도 |
| EFS 첨부 | 공유 시험 후 실제 첨부 이관 exit0. 두 AZ에서189,525bytes·1500:1500·동일SHA | 15:16:14 시험 파일과16:25:58 실제 첨부 파일 구분 |
| S3 객체·보안 | AES256·189,525bytes·image/jpeg, 다운로드SHA가 실제 원본과 일치. PAB4개true·Versioning Enabled·익명403 | 16:35:22·17:08:11 사용자 출력. S3 HTTPS403은 ALB HTTPS 완료와 다름 |
| 동기화·후속 앱 | 수동 Job Complete1/1, CronJob suspend=True. 17:27 Blue/Green 각2Pod Running·PVC Bound/RWX | 예약 실행·신규 파일 동기화·최종 후보 rollout/TG·업무 앱 기능은 추가 검증 |

### 진행률 등록과 해석

기존 [계산 기준](../docs/progress/README.md)의 **부분 구현 1점, 완료 기준과 실행 검증을 갖춘 항목 2점**으로 AWS 근거를 갱신했다. **AWS1 2/2, AWS2 1/2, AWS3 2/2, AWS4 0/2 — 등록 기준 합계 5/8**이다. 실제 원격 집계는 [main 진행률 Issue #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)과 [Actions](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/actions/workflows/project-progress.yml)에서 확인한다. 계산 코드와 다른 팀원의 증빙은 변경하지 않았다.

앞선 0/8 기록은 1차 검색 실패·구현 등록 누락과 부분 구현 기준을 지나치게 엄격하게 적용한 당시 판단이다. 이번에는 실제 명령·출력을 추가 회수하고 원본과 대조해 보완했다. [이전 판단과 후속 정정](operations/1128-progress-review.md)을 남겼다. 5/8은 저장소 구축 지표이며 전체 요구사항·장애 복구·운영 전환이 모두 끝났다는 뜻은 아니다.

### 실제 화면과 출처

11/27 원본 캡처는 기존9장에 저장된 보안 그룹3장을 더해 **12장**을 연결했다. 11/26의 기존7장은 보존했다. 성공 화면을 새로 생성하지 않았고 원본의 민감 영역만 불투명하게 제거했다. 전체 번호·시각·목적·증명 범위는 작업일지와 [발표 자료 색인](../docs/presentation/README.md)에 있다.

![실제 Blue 대상2개 Healthy](evidence/1127-alb-blue-targets-masked.png)

![RDS의 저장된 TCP3306 인바운드 규칙](evidence/1127-rds-security-group-masked.png)

### 다음 작업

1. 실제 JSP Green 후보의 rollout·target health, RDS 공지/첨부 조회와 EFS 다운로드·쓰기 확인.
2. 사용자와11/30로 미룬 신규 파일 예약 동기화 시험. 현재 CronJob은 정지 상태.
3. 도메인·ACM·HTTPS 및 CloudFront/OAC 검증 후 FILE_BASE_URL 합의.
4. 워커 장애·대체 준비 시간·모니터링·비용 실측.

추가 원문이 필요한 것은 실제 Terraform·IAM/RBAC·PV/PVC·ServiceAccount/CronJob 파일과 LBC 이미지 태그·후속 시험 결과다. 이미 확보한 명령·해시·인계 파일·스키마·이미지를 다시 요청하지 않는다. 과거 대화는 선별 결과만 회수됐으므로 모든 메시지·PC/EC2 파일을 열람한 것으로 표현하지 않는다.

아래11/26과 DAY2 항목은 **그날의 이력**이다. 최신 상태는 맨 위 DAY3 표를 따른다.

## 11/26 초기 인계 기록 (이력)

[팀 공유 인계 PR #15](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/15)의 AWS 담당자 보고 기준으로 Terraform EKS 및 Managed Node Group 구축 완료: 두 프라이빗 앱 서브넷의 t3.medium 워커 2대, Private Only API, 워커 2/2 Ready 및 시스템 Pod 6/6 Running, 재시작 0회. 실제 Terraform 원본·검증 화면 및 로그는 추가 제출 대기 중이다.

Access Entry와 notice namespace RBAC 설정 진행 중이며 Ansible 접속 검증, AWS Load Balancer Controller 및 ALB Blue/Green 구성은 후속 작업이다.

[상세 작업일지](WORKLOG.md) · [EKS 구축 보고 및 CI/CD 인계](infrastructure/eks-handoff-2026-11-26.md)

## 작업 체크리스트

- [ ] 예산·가동 시간을 합의하고 Jenkins EC2 접근 경로와 Poll SCM 기준을 강찬영에게 전달한다. Webhook 도입은 공개 수신 경로를 별도 합의한 경우에 검토한다.
- [ ] 두 AZ의 EKS와 HTTPS ALB를 준비하고 ECR 위치·대상 그룹·전환 및 복귀 절차를 강찬영과 대조한다.
- [ ] 원본 게시글과 첨부파일을 RDS·S3로 이관하고 이준호와 [이관 결과](migration/)를 검증한다.
- [ ] 워커 장애 영향·ASG 교체 시간, 백업 복원과 블루그린 중복 운영 비용을 [운영 기록](operations/)에 남긴다.

[첫날 작업표와 파트 간 인계](../docs/delivery/README.md#첫날-작업표) · [시연 결과 기록](../docs/delivery/README.md#결과-기록표) · [작업 양식](../docs/templates/README.md) · [작업 이슈 열기](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/new?template=team-task.yml) · [인계 요청](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/new?template=handoff.yml)

## 팀 연동

이준호와 이관을 대조하고, 강찬영과 ECR 저장소·EKS 대상·ALB 전환 및 복귀 절차를 연결한다.

## 11/26 기반 구축 상세 (이력)

[상세 작업일지](WORKLOG.md) · [EKS 관찰 기록](verification/1126-eks-observations.log) · [원문 CLI의 공개용 발췌](verification/1126-aws-cli-masked.log) · [실제 캡처](evidence/) · [인계 Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)

이번 기록은 프로젝트 대화에서 확인한 실행 결과와 실제 첨부 원본, 최신 팀 로그를 모아 작성했다. 회수한 결과의 요약과 원문 발췌를 구분하며, 원본을 확보하지 못한 Terraform 코드를 재작성해 실행한 파일처럼 올리지 않는다.

| 항목 | 현재 확인한 상태 | 근거·남은 범위 |
| --- | --- | --- |
| VPC·서브넷·NAT | 두 AZ의 public/app/data 서브넷 6개, 콘솔에서 모두 Available. 실제 CLI에서 NAT Gateway 1개 available | [VPC 화면](evidence/1126-vpc-map-masked.png), [서브넷 화면](evidence/1126-subnets-masked.png), [CLI](verification/1126-aws-cli-masked.log). 모든 경로의 통신 시험과는 구분 |
| 보안 그룹 | 프로젝트 SG 목록과 Jenkins SG → Ansible SG의 SSH/TCP 22 허용 규칙 확인 | [SG 목록](evidence/1126-security-groups-masked.png), [인바운드](evidence/1126-ansible-ssh-rule-masked.png). 원본에서 두 SG ID를 대조하고 공개본은 식별자를 가림 |
| EKS·노드 그룹 | 계획에서 Kubernetes 1.37, private API, 앱 서브넷 2개, t3.medium·desired 2/min 2/max 3. 적용 후 회수한 출력에서 버전 1.37 및 노드 그룹 ACTIVE | [EKS 관찰 기록](verification/1126-eks-observations.log). 계획값과 실제 관찰 결과를 구분 |
| Kubernetes 실행 상태 | 17:16 KST 기준 노드 2대 Ready, 확인된 시스템 Pod 6개 Running·restart 0 | 실제 노드 버전 v1.37.1-eks-9adbfea, Amazon Linux 2023. 노드별 AZ와 업무 앱 배포는 미검증 |
| CI/CD 인계 | 팀원 로그의 Jenkins → Ansible SSH·local ping·STS 및 테스트 앱 빌드 성공 참조 | [원격 점검](../cicd/verification/ansible-remote-check.log), [Jenkins #8](../cicd/verification/smoke-test-build-8-ansible.log). EKS 업무 앱 배포 성공으로 확대하지 않음 |
| RDS | DB 서브넷 그룹 생성 완료에 대한 사용자 보고 | DB 인스턴스·실제 접속·데이터 이관 완료와 구분 |
| 도메인·ACM | 실제 도메인 등록 실패 화면 확보, 이후 도메인·ACM 작업 보류 보고 | [등록 실패](evidence/1126-domain-registration-failed-masked.png), [사용 불가 오류](evidence/1126-domain-unavailable-masked.png). 초기 HTTP 후 HTTPS 전환을 협의하는 공통 기준 적용 |

11/26 당시 첫 네 개의 체크리스트는 여러 인수 조건을 묶은 항목이었다. 일부 기반 구축만 확인된 상태에서 전체 완료로 체크하지 않는다. AWS1에는 노드·시스템 Pod의 **부분 실행 근거만** 등록하며, 두 AZ의 EKS 구현 전체를 입증하는 근거가 없으므로 점수를 임의 상향하지 않는다.

## 11/26 사용 기술과 확인 범위 (이력)

VPC·서브넷·보안 그룹은 서비스와 관리 통신의 경계를 구성하고, NAT는 프라이빗 계층의 외부 접근 경로를 마련한다. Terraform은 EKS 변경 계획을 관리하고 EKS 관리형 노드 그룹은 Kubernetes 실행 기반을 제공한다. Ansible·AWS CLI·IAM Role은 CI/CD의 원격 작업과 AWS 접근에 사용한다. 선정 목적과 실제 성능·비용 개선 실측은 별도로 구분한다.

팀원 원격 점검 로그의 도구 버전은 Ansible Core 2.16.3, Python 3.12.3, Git 2.43.0, AWS CLI 2.42.4다. Terraform CLI 및 kubectl 클라이언트 버전은 아직 원문으로 확인하지 못했다. 명령별 사용 이유와 환경·권한의 확인 범위는 [작업일지](WORKLOG.md)에 정리했다.

## 전체 설계와 실제 기반 화면

아래 구성도는 저장소의 **공통 설계**다. 배치도 자체를 모든 서비스의 구축 완료 증거로 사용하지 않는다.

![팀 공통 아키텍처 설계](../docs/images/architecture.svg)

### VPC의 두 AZ 및 세 계층 서브넷

![실제 VPC 리소스맵: 서브넷 6개와 라우팅·네트워크 연결](evidence/1126-vpc-map-masked.png)

실제 AWS 콘솔 원본의 식별자를 불투명하게 제거한 사본이다. ap-northeast-2a/c의 public/app/data 구성, 서브넷 6개, 라우팅 테이블 4개와 IGW·NAT 항목을 보여 준다. 네트워크 연결 2개는 **IGW와 NAT**이며 NAT Gateway 2개라는 뜻이 아니다.

![실제 서브넷 6개의 Available 상태](evidence/1126-subnets-masked.png)

서브넷의 Available 상태를 확인한 화면이며 EKS 노드가 두 AZ에 분산됐다는 증거는 별도로 필요하다. 나머지 실제 캡처 5장과 설명은 [작업일지](WORKLOG.md)와 [발표 자료 색인](../docs/presentation/README.md)에 연결했다.

## 11/26 당시 다음 작업과 협업 (이력)

1. **이우빈:** 사용한 Terraform 원본·실제 EKS 설정과 노드 AZ 라벨을 확보해 구성과 관찰 결과를 대조한다.
2. **이우빈 ↔ 강찬영:** PR #15에 기록된 Access Entry 및 `notice` namespace / `smoke-deployers` RBAC 설정 진행 상태를 인계하고, 동일 Ansible 역할의 `eks:ListClusters` 상태와 필요한 EKS Access Entry/RBAC·프라이빗 API 접근을 확인한다. 사용자 kubectl 성공을 다른 주체의 권한 해결로 간주하지 않는다.
3. **이우빈 ↔ 강찬영·이준호:** 실제 후보 앱, RDS·첨부 저장소 조건을 [Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)에서 맞춘 뒤 EKS 배포·접속을 검증한다.
4. **이우빈:** ALB 전환·복귀, 데이터 이관 대조, 워커 장애·복구 시간·비용을 실제 실행 순서대로 기록한다.

아웃바운드 캡처는 전체 트래픽 `0.0.0.0/0` 규칙을 보여 주지만 화면에 SG 이름이 없다. 어느 SG인지 원본 문맥과 대조한 뒤 필요한 최소 권한 범위를 협의한다. 이미 제한한 것처럼 기록하거나 이번 문서 작업으로 AWS 구성을 임의 변경하지 않는다.
