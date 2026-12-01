# 2026-12-01 DAY4 — HTTPS, 워커 교체, Descheduler 및 접근 통제

초기 기록 기준: 17:15 KST. 후속 수집 기준과 원본 대조는 [17:28 KST 출처 색인](../verification/1201-source-index.md)을 따른다. 초기 검색 범위는 프로젝트 대화 「4일차 시작 및 검증」「도메인 구매 연결 방법」「IAM 권한 준비」의 선별 회수와 당일 Library 텍스트·화면 및 팀 main 자료. 전체 대화나 EC2 로컬 파일을 직접 열람한 것은 아니다. 이번 GitHub 정리는 AWS 재실행이 아니다. 설계: [공용 아키텍처](../../docs/architecture/README.md), [통신표](../../docs/architecture/ip-plan.md). 리전 ap-northeast-2, 워커 v1.37.1-eks-9adbfea, Descheduler Helm chart 0.37.0. 실제 관리주소/계정/인스턴스 식별자/쿠키 제외.

## 시간순 검증
| KST | 확인 내용 | 근거 종류 |
| --- | --- | --- |
| 09:48:12 | 기존 HTTP80 Blue100/Green0, TG 각 Healthy2 | 사용자 출력 회수 |
| 11:01:34 | Worker2 drain 및 SchedulingDisabled, Blue/Green 재배치 중 각 1/2, EFS CSI controller 2/2, CoreDNS 2 Running | 사용자 출력 회수 |
| 11:38:01~11:59:05 | Cloudflare 도메인, Route 53 하위 영역 NS 위임, 서울 ACM ISSUED, 기존 HTTP listener 확인 | 사용자 회수 및 [팀 HTTPS 인계](../../cicd/verification/1201-https-handoff.md) |
| 12:37:20~12:39:57 | HTTPS /health와 /notices 294건 모두 200 | 직접 첨부 CSV 전사 [원문 행](../verification/1201-worker-https.csv) |
| 12:38:59 | 신규 워커 NotReady 최초 관측 | [노드 로그](../verification/1201-worker-nodes.log) |
| 12:39:10 | 신규 워커 Ready 최초 관측, 기존 노드는 여전히 SchedulingDisabled | 같은 원문 |
| 12:40:07 | 기존 워커 사라짐, 두 AZ 각각 Ready | 같은 원문 |
| 12:42:00 | 기존 인스턴스 Unhealthy 지정 및 교체 요청 수락, Desired 2, 신규 Healthy/InService, 기존 Terminating:Wait | 사용자 출력 회수; 메시지 시각은 실행 시각 아님 |
| 12:47경 | 양쪽 워커 Ready, Blue/Green 각 2/2, /health와 /notices HTTP/2 200, ASG Desired2·두 AZ InService/Healthy | 실제 화면 image(20261201-034718).png, image(20261201-034732).webp 직접 열람 |
| 14:24~14:46 | Descheduler dry-run 설치 및 정책 수정, Green·Blue 각각 실제 Job 1개 퇴거, 중간 1/2와 dry-run 복귀 | 직접 첨부 발췌 [로그](../verification/1201-descheduler-excerpts.log) |
| 15:09:48~15:11:57 | 양쪽 2/2 및 두 AZ 각 슬롯 1개, PDB 허용 중단 각 1, CronJob 5분/Asia-Seoul/suspend false/dry-run false; 예약 최근 3회 퇴거 0, HTTPS 200 | 사용자 결과 회수; 팀 인계도 분산 확인 |
| 15:21~15:42:58 | HTTP 301, TLS 검증 HTTPS 200, Jenkins VERIFY SUCCESS, 양 슬롯 Ready2 Healthy2, Slack 성공 | 강찬영 직접 실행 [팀 로그](../../cicd/verification/1201-https-handoff.md); 실제 신규 전환/롤백 아님 |
| 17:00:35 | RBAC 가상 주체 smoke-rbac-check, smoke-deployers 그룹 허용7/7·차단3/3; IAM 시뮬레이터 443 ModifyListener allowed, 80 implicitDeny 및 MissingContext aws:RequestedRegion | 사용자 결과 회수, 실 Ansible 역할 호출과 구별 |

## HTTPS
Cloudflare 부모 DNS → Route 53 notice 하위 영역 → ALB 443 ACM → Blue/Green IP TG → EKS :8080 → RDS/EFS. HTTP80은 301 redirect, 443 기본 전달만 배포 대상으로 인계. 루트 도메인과 notice 서비스 주소를 혼동해 DNS A 없음/curl60을 관찰한 팀원은 인증서 SAN과 올바른 서비스 주소를 대조하여 해결했다. 실제 TLS 검증은 팀 인계 문서 참조. CloudFront 파일 배포 주소와 ALB 서비스 TLS는 별도. 11/30 HTTP 전환·롤백은 이미 검증됐으나 12/1 HTTPS 신규 전환·자동 롤백은 아직 미실행이므로 AWS2 검증점수는 보수적으로 유지한다.

## 워커 교체 및 측정
Cordon/drain → 업무 Pod를 남은 워커에 재배치 → 수동 Unhealthy 지정으로 ASG 교체 유도 → 신규 노드 Ready → 기존 노드 제거 → 두 AZ 및 앱 복구 확인. 실제 비예고 장애와 달리 계획된 drain 후 강제 health 변경 시험이다. 직접 확보한 노드 표본의 최초 신규 Ready 12:39:10, 최초 기존 노드 없음 12:40:07; 추가 확인한 시작 마커 화면으로 38초/95초를 대조했다(아래 후속 대조). HTTP 표본은 12:37:20~12:39:57로 기존 노드 객체 제거 이후까지 포함하지 않는다. 최종 12:47경 HTTPS 200 및 ASG Healthy2 화면을 별도로 확인했다. 측정 구간 실패0은 전체 장애 무중단 보장이 아니다.
실제 조회/측정 명령 발췌 (호스트 치환):
```bash
kubectl get nodes -L topology.kubernetes.io/zone
kubectl get pods -n notice -o wide
kubectl get deployments -n notice
LOG="$HOME/worker-https-$(date +%Y%m%d-%H%M%S).csv"
echo "timestamp,path,http_code" | tee "$LOG"
while true
do
  for PATH_URI in /health /notices
  do
    CODE=$(curl -s --connect-timeout 3 --max-time 5 -o /dev/null -w '%{http_code}' "https://${NOTICE_DOMAIN}${PATH_URI}") || CODE=000
    echo "$(date -u +%FT%TZ),${PATH_URI},${CODE}"
  done
  sleep 1
done | tee -a "$LOG"
```
NOTICE_DOMAIN은 환경에서 설정. 실제 원문 첨부 붙여넣은 텍스트(2).txt (12:41:05 첨부업로드), 붙여넣은 텍스트(1)(8).txt (12:40:52 첨부업로드). 시간은 로그 UTC를 KST로 환산. 별도 화면에서는 describe-auto-scaling-groups 결과 Desired2, AZ 2a/2c 각각 InService Healthy. 초기정리의이미지미게시상태는후속보완에서해소했다. 실제캡처14장을마스킹해 [출처색인](../verification/1201-source-index.md)에연결한다.

## Descheduler / PDB
새 워커 Ready만으로 기존 Pod가 자동 균등 분산되지는 않는다. topology spread 위반 해소에 Descheduler와 PDB를 사용한다. 실제 chart 0.37.0 설치 및 revision1~7 경과, maxNoOfPodsToEvictTotal/PerNode/PerNamespace 각각 1, RemovePodsViolatingTopologySpreadConstraint 정책, notice 대상. Green 14:37:32, Blue 14:45:45 실제 로그에서 각각 totalEvicted=1. 퇴거 직후 해당 Deployment 1/2이므로 다음 슬롯 진행 전 Ready 회복을 확인해야 한다. 15시 후속 결과는 두 슬롯 2/2와 2AZ 분산, PDB 허용 중단 1, 예약 실행 5분 및 최근 3회 퇴거0이라는 회수 요약. 초기 정리 뒤 Green·Blue 시험 values 전문53행과 PDB 전체전사를 확보했고, 마지막 예약 성공Job3개의실제화면도 대조했다. 최종 운영values 전체원문은여전히미확보. PDB는 자발적 중단 제한이지 비자발적 장애의 완전한 방어가 아니다. CI/CD 공용 lock과 CronJob suspend 상태 저장/복원은 팀 협의 및 구현 필요.

## 권한 및 남은 작업
17:00:35 RBAC 7 yes/3 no는 impersonation 검사이며 실 Ansible 역할의 직접 실행과 구분한다. 443 allowed/80 implicitDeny는 IAM simulation이며 80의 MissingContext를 해소해 재검사할 필요가 있다. 실제 listener 변경은 이 검증에서 하지 않았다. 개인 SecretAdmin 회수 및 Terraform AdministratorAccess 축소, 비용 기준 대조, FILE_BASE_URL, Redis 운영 전환, S3 동기화 운영 재개는 별도. GNS3-AWS VPN은 검토 단계. [인계 #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11) 및 [알림 설계 #45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45) 기존 유지.

## 발표 및 점수
HTTPS 301→200 및 TLS, 294/294, 두 AZ Ready 및 ASG Healthy2, Descheduler 각 1개 퇴거 후 균등 분산을 발표 후보로 사용한다. 38초/95초는 시작 마커와 주기적 노드 관측의 차이로 표시. AWS4는 기존 CloudWatch 구현 증빙과 직접 첨부의 연속 요청·노드 교체/복구 및 최종 ASG 화면을 함께 연결해 verification을 등록한다. AWS1·3 유지, AWS2는 HTTPS 신규 전환·복귀 전까지 유지. 공식 점수는 main 병합 후 자동 집계만 확정한다.

## 원본 화면 후속 대조 — 시작 시각 및 PDB/예약 실행 보완

PR #53 병합 뒤 같은 12/1 첨부를 추가로 직접 열람했다. 기존 기록의 '시작시각 미확보'는 아래 원문 확인으로 해소됐다. PR53/54당시는이미지미게시였으나, 이후실제원본파일확보로공개사본14장을추가했다. 당시화면전사와새로확보한파일을 [출처색인](../verification/1201-source-index.md)에서대조한다.

| 원본 이미지 (첨부 업로드 KST; 후속 원본 메타데이터로 대조) | 실제 확인 |
| --- | --- |
| image(10).webp (12:43:45) | START_TIME=2026-12-01T03:38:32Z, aws autoscaling set-instance-health --instance-id "$OLD_ID" --health-status Unhealthy --region "$REGION" 실행 후 ASG REPLACEMENT REQUEST ACCEPTED |
| image(20261201-034409).webp (12:44:09) | Desired2, 신규 AZ c Healthy/InService, 기존 AZ c Unhealthy/Terminating:Wait, 기존 AZ a Healthy/InService |
| image(20261201-034538).png (12:45:37) | 03:38:59Z 신규 NotReady, 03:39:10Z Ready |
| image(20261201-034718).png (12:47:17) | 노드 2 Ready, 양 슬롯 2/2, 03:47:04Z /health·/notices HTTP/2 200 (쿠키 제외) |
| image(20261201-034732).webp (12:47:31) | Desired2, AZ a/c 각각 Healthy/InService |
| image(20261201-052109).png (14:21:07) | PDB 양 슬롯 minAvailable1 및 ALLOWED DISRUPTIONS1, server dry-run·실제 created, Helm repo add/update 성공. [PDB 설정 원문 전사](../infrastructure/1201-notice-pdb.yaml) |
| image(20261201-061805).png (15:18:04) | 예약 Job 06:00:01 / 06:05:01 / 06:15:01 UTC totalEvicted=0 (세 최근 성공 Job만, 모든 5분 구간 보장 아님) |
| image(20261201-061857).png (15:18:56) | 두 AZ 각 Blue/Green1, 양 Deployment 2/2, 양 PDB 허용 중단1, /health·/notices 200 |
| image(20261201-062215).png (15:22:14) | CronJob concurrency Forbid, --dry-run=false --v=4, Asia/Seoul 5분, suspend False, active0 |
| image(20261201-062239).png (15:22:38) | 양 TG 각 2 healthy (실제 대상 IP 제외) |
| image(20261201-062329).png (15:23:28) | Green·Blue 각 totalEvicted=1 실제 로그 재확인 |

**시각 계산:** 시작 마커 12:38:32 KST → 신규 Ready 최초 관측 12:39:10 = **38초**; → 기존 노드 제거 최초 관측 12:40:07 = **95초**. API 실제 요청 수락 타임스탬프가 아니라 사용자가 명령 직전에 출력한 시작 마커와 주기적 kubectl 관측값의 차이다. 요청 CSV 294/294는 12:37:20~12:39:57까지이며 CSV 종료부터 기존 노드가 목록에서 처음 제외되기까지 10초 및 그 이후의 연속 표본은 없다. 최종 12:47 HTTPS 200/ASG2는 별도 확인.

PDB 설정은 화면에 표시된 원문 전사이며 [Green 격리 시험 Helm values](../infrastructure/1201-descheduler-green-test-values.yaml.example)는 실제 텍스트 첨부 cat 결과를 그대로 저장했다. 이 파일은 예약 정지 및 dry-run 기본값을 가진 **당시 Green 단독 시험 파일**로, 실제 수동 퇴거 시험에서는 CLI override를 사용했다. 운영 최종 values 원문 전체로 오인하지 않는다.

### 저장소 검사 보완

PR #54 최초 설정 검사에서 kubeconform이 Helm values의 `kind: CronJob`을 독립 Kubernetes manifest로 오인하여 `missing 'apiVersion' key`를 반환했다. PDB 두 리소스는 유효 판정이었다. Helm values는 API manifest가 아니므로 내용은 그대로 보존하고 `.yaml.example`로 구분했다. 재현 시 로컬에서 원래 이름으로 복사하여 `helm template -f`를 수행하고 렌더링된 manifest를 검증한다. 공용 검사 규칙은 변경하지 않았다.


## 실제 원본·상세 경과 후속 통합

PR53/54 후 새로 확보한 실제 이미지 14장과 상세 로그를 통합했다. [HTTPS·권한 검사](../infrastructure/1201-https-and-rbac.md), [워커·PDB·Descheduler 전체 과정](1201-worker-and-descheduler.md), [원본·시각 색인](../verification/1201-source-index.md), [진행률 판정](../../docs/progress/1201-aws-evidence-audit.md)을 따른다. 위 이미지 표의 초기 파일 시각은 자료 생성 시각이며, 이번 색인은 첨부 업로드 메타데이터 시각을 별도 사용한다.

기존 CSV·Green/PDB 원문은 중복 생성하지 않고 Blue 시험 values를 추가했다. 오전 루프백 500은 의도한 오류 검출, ALB ARN 누락은 ValidationError, drain의 emptyDir 거부는 서버 dry-run 결과로 구분했다. 기존 대상 NotReady부터 CSV 종료까지 26건 모두 200이 실제 겹치지만, CSV는 목록 제외 10초 전 끝난다. 전체 제거 후 관찰 구간 무중단으로 확대하지 않는다. 이후 슬롯별 2AZ 분산·예약 설정·성공 3회 로그를 직접 확인했고, 현재 443 전환/롤백·실제 Ansible 주체 확인은 남아 AWS 7/8을 유지한다.
