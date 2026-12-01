# 2026-12-01 DAY4 — AWS 자료 출처와 수집 범위

담당: 이우빈. 작업일은 **Asia/Seoul 2026-12-01**이다. 요청 양식에 남은 11/26을 오늘 작업일로 사용하지 않는다. 초기 대조 main은 `0a43b17`, 예약 작업 PR #53·#54 이후 통합 기준 main은 `b9d56da`다. 이번 게시 중 AWS 명령을 다시 실행하지 않았다.

## 검색 범위·수집 기준

Personal Context 실제 검색으로 프로젝트 전체의 당일 작업을 찾고, 「4일차 시작 및 검증」「도메인 구매 연결 방법」「IAM 권한 준비」와 관련 후속 메시지를 좁혀 조회했다. 대화 생성일이 아니라 **각 메시지의 한국 날짜**를 사용했다. 회수 결과에는 사용자 사실, 이전 어시스턴트 제안, 관련 파일과 축약·잘린 문장이 섞여 있어 사용자 실행 내용과 실제 첨부를 대조했다.

당일 대화 재조회 기준은 **17:28 KST**다. 최신 실행 내용으로 회수한 메시지는 **17:00:35 KST**의 RBAC/IAM 검사이며, 이후 실제 Ansible 주체 재검사·지역 context 보완·HTTPS443 전환/롤백·권한 회수 결과는 검색되지 않았다. 이 결과는 해당 작업이 실제로 없었다는 증명이 아니다. 전체 대화 전문을 모두 열람했다고 보장하지 않는다.

위 제목은 검색 대상으로 사용한 대화 제목이다. 메시지별 원제목·대화 링크를 별도로 재조회했으나 결과가 제공되지 않아, 아래 메시지를 특정 원제목에 임의 배정하지 않는다. 제목이 회수되지 않았다는 이유로 이미 확인한 결과를 삭제하거나 사용자에게 다시 붙여넣도록 요구하지 않는다.

프로젝트 첨부는 **12/1 00:00~17:12 KST** 범위에서 반환된 **72개(이미지63·텍스트9)**를 실제로 읽을 수 있는 파일로 확보했다. 최신 첨부 업로드 시각은 **15:23:28 KST**다. 이미지 중 실제 AWS 근거 14장을 선별해 공개용 사본을 만들었다. 다른 학원 실습·이전 프로젝트·자격증 자료·GNS3/VPN 계획·GitHub 자동화 예시 화면은 AWS 구축 성공 근거에서 제외했다.

## 메시지별 회수 결과

| 메시지 KST | 회수 내용 | 근거 수준·후속 대조 |
| --- | --- | --- |
| 09:22:53 | 4일차 시작 및 전날 블루그린 오류 검증 요청 | 작업 요청. 실제 시험 성공으로 계산하지 않음 |
| 11:01:34 | drain의 emptyDir 차단 뒤 `--delete-emptydir-data` 사용, 대상 SchedulingDisabled·앱 재배치, EFS controller2/2·PV/PVC Bound | 검색에서 회수한 사용자 실행 내용. 전체 drain 성공 로그 파일은 미확보. 실제 dry-run 오류 캡처 및 정오의 비워진 노드 관측과 대조 |
| 11:38:01 / 11:59:05 | Cloudflare 부모/Route53 하위 위임, 서울 ACM ISSUED, 당시 HTTP80 Blue100/Green0 | 사용자 실행 내용 회수 + ACM 실제 캡처 + 팀 HTTPS 직접 검증 |
| 15:09:48 / 15:11:57 | Blue·Green 각2/2, 슬롯별 두 AZ, PDB 각1, 예약 설정과 조회된 성공3회 eviction0·HTTPS200 | 사용자 실행 내용 회수. 후속 캡처의 구성·성공 Job 로그와 별도로 대조. 메시지의 최근3회와 후속 06:00·06:05·06:15 UTC 화면은 동일한 Job 집합이라고 확정하지 않음 |
| 17:00:35 | RBAC 그룹 impersonation 허용7/7·차단3/3, IAM simulator443 allowed/80 implicitDeny·지역context누락 | 사용자 실행 내용 회수. 실제 Ansible 역할 호출·실제 listener 변경 성공으로 확대하지 않음 |

메시지 시각, 파일 업로드 시각, 화면/로그 내부 실행 시각은 서로 다른 값이다. 파일명에 들어 있는 시각도 실행 시각으로 확정하지 않는다. 과거 11/26·27·30 성과는 해당 날짜의 기록으로 유지한다.

## 실제 텍스트 원본 9개

| 원본 이름 | 업로드 KST | 보존 위치·범위 |
| --- | --- | --- |
| 붙여넣은 텍스트(1)(6).txt | 09:59:33 | [오전 조사](1201-morning-inspection.log): Green env 이름·rollout·ECR 이력 |
| 붙여넣은 텍스트(1)(7).txt | 10:04:16 | 같은 로그: Jenkins job 설정·시각 없는 과거 빌드 결과 |
| 붙여넣은 텍스트(1)(8).txt | 12:40:52 | [노드 관측](1201-worker-nodes.log): 실제 UTC 시계열·후속 앱 편중 |
| 붙여넣은 텍스트(2).txt | 12:41:05 | [CSV 원문294행](1201-worker-https.csv), [측정 전 상태·명령·집계](1201-worker-nodes.log) |
| 붙여넣은 텍스트(1)(9).txt | 14:26:09 | [Descheduler 로그](1201-descheduler-excerpts.log): chart 설치·revision1·dry-run |
| 붙여넣은 텍스트(1)(10).txt | 14:29:27 | 같은 로그: revision2·추가 진단 |
| 붙여넣은 텍스트(1)(20261201-053407).txt | 14:34:06 | 같은 로그: protection 변경·revision3·dry-run0 |
| 붙여넣은 텍스트(1)(20261201-053824).txt | 14:38:23 | [Green values](../infrastructure/1201-descheduler-green-test-values.yaml.example) 전문53행, 실제 eviction·복원 |
| 붙여넣은 텍스트(1)(20261201-054631).txt | 14:46:30 | [Blue values](../infrastructure/1201-descheduler-blue-test-values.yaml.example) 전문53행, Green Ready·Blue eviction·복원 |

CSV·Green values·[PDB](../infrastructure/1201-notice-pdb.yaml)는 PR #53·#54의 기존 파일과 실제 원문을 대조해 중복 저장하지 않았다. PDB는 캡처에 표시된 두 리소스 전체의 전사이며 원본 파일을 직접 받은 것으로 표현하지 않는다. 두 values는 원래 순서·들여쓰기를 보존한 시험 입력이며, 최종 운영 values와 다르다. 실제 적용 override와 실행 순서는 [상세 문서](../operations/1201-worker-and-descheduler.md)에 있다.

로그는 원문에서 확보한 명령·출력의 선택 구간을 원래 순서로 보존했다. 생략된 반복 debug/pager 구간을 표시하고, 실제 관리 주소·계정·ARN·노드/Pod 식별자는 일관된 자리표시자로 치환했다. 원문이 없는 Terraform·RBAC·최종 Helm 설정을 실행한 파일처럼 재구성하지 않았다.

## 실제 공개 캡처 14장

불투명 마스킹으로 민감 영역을 제거하고 PNG 메타데이터를 제거했다. 원본 크기와 마스킹 밖 RGB 픽셀은 유지하며 실제 성공 화면을 생성하지 않았다. 공개 서비스 도메인과 로컬 테스트의 루프백 주소는 유지한다. 번호·목적·한계는 [WORKLOG](../WORKLOG.md) 및 [발표 후보](../../docs/presentation/README.md)와 동일하다.

| 번호 | 공개 사본 | 원본 이름 | 업로드 KST | 확인점·한계 |
| --- | --- | --- | --- | --- |
| 1 | [1201-acm-issued-masked.png](../evidence/1201-acm-issued-masked.png) | image(2).webp | 11:55:36 | ACM 인증서 발급됨, RSA 2048. 갱신 화면 2026-12-01 11:55:13 KST. 당시 사용 중 아니요. 이 화면만으로 ALB 연결은 입증하지 않음. |
| 2 | [1201-alb-https-redirect-tls-masked.png](../evidence/1201-alb-https-redirect-tls-masked.png) | image(20261201-031628).png | 12:16:27 | HTTP 301 → HTTPS 200, OpenSSL 호스트명 및 인증서 검증 성공. 2026-12-01 03:15:54–03:16:07 UTC HTTP 헤더. Verify return code: 0 (ok). 단일 시점 결과. |
| 3 | [1201-asg-replacement-request-masked.png](../evidence/1201-asg-replacement-request-masked.png) | image(10).webp | 12:43:45 | ASG Unhealthy 교체 요청 수락. START_TIME 2026-12-01T03:38:32Z. 사전 cordon 후 Unhealthy를 지정한 통제 실험이며 자연 장애가 아님. |
| 4 | [1201-worker-new-node-ready-masked.png](../evidence/1201-worker-new-node-ready-masked.png) | image(20261201-034538).png | 12:45:37 | 교체 신규 노드 NotReady → Ready 시각. 03:38:59/03:39:05 NotReady, 03:39:10Z Ready. 명령 직전 START_TIME 03:38:32Z와 비교하면 38초. 기존 노드 행도 보존. |
| 5 | [1201-worker-final-ready-https-masked.png](../evidence/1201-worker-final-ready-https-masked.png) | image(20261201-034718).png | 12:47:17 | 교체 후 노드 2 Ready, Blue/Green 2/2, HTTPS 엔드포인트 200. 03:47:04Z 두 경로 헤더. 쿠키와 실제 관리 주소를 제거. |
| 6 | [1201-asg-two-healthy-masked.png](../evidence/1201-asg-two-healthy-masked.png) | image(20261201-034732).webp | 12:47:31 | ASG Desired 2, 2a/2c 각각 InService/Healthy. 화면 내 자체 시각이 없어 95초 계산의 단독 근거로 사용하지 않음. |
| 7 | [1201-pdb-created-masked.png](../evidence/1201-pdb-created-masked.png) | image(20261201-052109).png | 14:21:07 | PDB 두 개 원문 YAML, server dry-run, 실제 생성 및 조회. 각 슬롯 minAvailable 1, allowedDisruptions 1. Descheduler 설치 증거는 이 화면에 없음. |
| 8 | [1201-descheduler-three-runs-masked.png](../evidence/1201-descheduler-three-runs-masked.png) | image(20261201-061805).png | 15:18:04 | 성공 예약 Job 세 개에서 totalEvicted=0/evictionRequests=0. 06:00,06:05,06:15 UTC 로그. 연속 세 번 5분 간격 실행으로 표현하지 않음. |
| 9 | [1201-final-topology-pdb-https-masked.png](../evidence/1201-final-topology-pdb-https-masked.png) | image(20261201-061857).png | 15:18:56 | 슬롯별 두 AZ 분산, Blue/Green 각 2/2, PDB와 HTTPS 200. 각 슬롯 두 Pod의 ZONE/READY, PDB minAvailable1/allowedDisruptions1. 운영 전체 기간 무중단 의미는 아님. |
| 10 | [1201-descheduler-schedule-masked.png](../evidence/1201-descheduler-schedule-masked.png) | image(20261201-062215).png | 15:22:14 | Descheduler CronJob 운영 설정 조회. Forbid, --dry-run=false, */5 * * * *, Asia/Seoul, suspend False, ACTIVE 0. |
| 11 | [1201-final-target-groups-healthy-masked.png](../evidence/1201-final-target-groups-healthy-masked.png) | image(20261201-062239).png | 15:22:38 | Blue/Green 대상 그룹 각각 target 두 개 healthy. 실제 Target IP를 마스킹. 조회 시점의 상태이며 장기 가용성은 보장하지 않음. |
| 12 | [1201-descheduler-blue-green-evictions-masked.png](../evidence/1201-descheduler-blue-green-evictions-masked.png) | image(20261201-062329).png | 15:23:28 | Green/Blue 분산 복구 테스트에서 실제 Pod 퇴거 각 1개. Green 05:37:32Z, Blue 05:45:45Z, RemovePodsViolatingTopologySpreadConstraint, totalEvicted=1. 예약 정상 실행 무퇴거 결과와 구분. |
| 13 | [1201-drain-dry-run-blocked-masked.png](../evidence/1201-drain-dry-run-blocked-masked.png) | image(20261201-015940).png | 10:59:39 | drain server dry-run이 EFS CSI emptyDir 때문에 차단됨. 실제 drain 성공이 아님. --delete-emptydir-data가 필요하다는 오류만 관찰. 명령은 --dry-run=server. |
| 14 | [1201-local-fault-injection-detected-masked.png](../evidence/1201-local-fault-injection-detected-masked.png) | image(20261201-011554).png | 10:15:53 | 로컬 결함 주입 HTTP 500을 검사기가 감지. 루프백 테스트의 CHECKER_EXIT_CODE=1, EXPECTED FAILURE DETECTED. 실제 운영 서비스 장애 또는 배포 실패로 일반화하지 않음. |

## 팀원 원문과 아직 필요한 특정 자료

[CI/CD 12/1 HTTPS 인계](../../cicd/verification/1201-https-handoff.md)의 실제 Ansible/Jenkins VERIFY와 저장된 listener 조회를 연결한다. CI/CD 담당의 구현·검증을 이우빈 개인 실적으로 복제하지 않는다. [11/30 실제 전환·롤백](../../cicd/verification/1130-jsp-live-rollback.md)은 과거 HTTP 경로의 성공으로 보존한다.

현재 접근 가능한 자료에서 꼭 남은 것은 **최종 운영 Helm values 전문, 실제 적용 Role/RoleBinding 전문, 실제 Ansible 주체의 후속 권한 결과, 지역 context를 포함한 IAM 재검사, 현재 HTTPS443 실제 전환·복귀 로그**다. 기존294행 CSV·회수한 시험 values·이번14장 이미지는 재전송할 필요가 없다. PC·EC2의 전체 파일시스템이나 미첨부 Terraform 소스를 수집했다고 주장하지 않는다.

자료가 더 회수되면 원래 작업 날짜에 보완한다. 조회되지 않았다는 이유만으로 과거 확인 기록을 실패·미수행으로 바꾸지 않는다.
