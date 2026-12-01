# 12/1 워커 교체 관측과 Descheduler 시험

작업일은 **2026-12-01 KST**, 담당은 **이우빈 · AWS**다. 이 문서는 사용자가 공유한 실제 터미널 원문 9개와 캡처를 회수해 정리한 것이다. 이번 GitHub 게시 과정에서 EC2·EKS 명령을 새로 실행하지 않았다. 원문을 확보한 시험 입력만 저장했으며, 없던 Terraform 파일이나 최종 운영 values를 복원하지 않았다.

공통 설계는 [팀 아키텍처](../../docs/architecture/README.md), [IP 설계](../../docs/architecture/ip-plan.md), [요구사항](../../docs/requirements/README.md)을 따른다. 이 기록 때문에 인프라·IP·버전·팀원 설정을 변경하지 않았다.

## 1. 목적·환경·확인 범위

목적은 기존 워커 교체 중 서비스 응답을 관찰하고, 새 워커가 준비된 뒤에도 한 AZ에 남아 있는 Notice Pod를 PDB와 제한된 eviction으로 재분산하는 것이다. 실제 관측에서는 **교체 전 대상 노드에 앱 Pod가 없었고 이미 SchedulingDisabled였다**. 따라서 워커 교체 결과를 앱이 실행 중인 노드의 갑작스러운 장애 복구 결과로 확대하지 않는다.

| 항목 | 실제 원문으로 확인한 범위 |
| --- | --- |
| 실행 위치·사용자 | 관리 EC2의 `ec2-user` 셸에서 `kubectl`, `aws`, `helm`; Jenkins 조사에서는 `ubuntu`가 `sudo python3`로 로컬 job XML을 읽음 |
| AWS 위치 | `ap-northeast-2`, 기존 정상 워커 `2a`, 교체 대상·신규 워커 `2c` |
| 앱 | namespace `notice`, `notice-blue`·`notice-green`, 각 2 replicas |
| 노드 버전 | 조회된 kubelet `v1.37.1-eks-9adbfea`; 같은 시점의 전체 플랫폼 버전을 별도로 추정하지 않음 |
| Descheduler | Helm chart `descheduler/descheduler` 0.37.0, 렌더링된 이미지 `registry.k8s.io/descheduler/descheduler:v0.37.0` |
| 배포 위치 | `kube-system`, release·CronJob `smoke-descheduler`, schedule `*/5 * * * *` |
| 접근 권한 | 해당 명령의 실제 성공은 확인되나, 그 사실만으로 전체 AWS 관리자 권한이나 팀원 Ansible RBAC 완료를 뜻하지 않음 |

공개 파일에서는 실제 노드·관리 IP·리소스 ID를 치환했다. `<WORKER_A>`, `<OLD_WORKER_C>`, `<NEW_WORKER_C>`는 각각 정상 기존 노드·교체 대상·대체 노드다. Pod 이름도 동일 객체를 추적할 수 있는 자리표시자로 바꿨다. namespace·Deployment·PDB 등 팀 내 논리 이름과 공개 서비스 주소는 문맥상 필요한 범위만 남겼다.

## 2. 오전 조사와 오류: 이력 조회와 새 실행을 구분

텍스트 `(6)`에서는 Green Deployment 환경변수 **이름만** 조회하고 rollout revision 2~5 및 ECR 최근 이미지 메타데이터를 확인했다. 비밀번호·토큰 값은 조회 결과에 포함되지 않았다. 가장 최근 표시된 push는 `2026-11-30T15:09:39Z`, 즉 **12/1 00:09:39 KST**다. 이 화면은 ECR 보관 이력이며, 그 자체가 4일차 신규 앱 배포 성공이나 해당 이미지의 현재 실행을 증명하지 않는다.

텍스트 `(7)`에서는 Jenkins의 여섯 job 정의·파라미터·최근 build 결과와 workspace 경로를 읽었다. CI 최근 #31~#35는 SUCCESS였지만 각 실행 시각이 출력되지 않았다. JSP release에는 #1·#2 FAILURE와 #3·#4 SUCCESS가 함께 있고 CD에는 #2 FAILURE, #3·#4 SUCCESS가 있었다. 해당 기록을 모두 당일 신규 실행으로 계산하지 않는다. [조사 명령·출력 발췌](../verification/1201-morning-inspection.log)에 원래 순서를 남겼다.

당일 오전 오류를 최종 성공 기록에서 지우지 않는다. 다음은 **텍스트 9개에 없는 캡처 근거**이며 원문 캡처로 확인한 범위다. 캡처 파일명의 시각은 메시지·명령 실행 시각과 동일하다고 가정하지 않는다.

| 원본 캡처 | 확인한 현상 | 해석·남은 확인 |
| --- | --- | --- |
| `image(20261201-011554).png`, `012036` | `FAULT INJECTION: POST HTTP 500`, checker exit 1, `EXPECTED FAILURE DETECTED` | 루프백 대상으로 의도한 실패를 검출한 시험. 이 500을 운영 서비스의 지속 장애로 기록하지 않음. 원문 checker 소스 전체와 모든 복원 단계는 이 9개 텍스트에 없음 |
| `image(20261201-011723).png` | `DescribeListeners` 호출에 `A load balancer ARN must be specified`; 그 화면의 PDB 조회는 없음 | `$ALB_ARN`을 전달한 조회가 유효한 ARN을 받지 못한 현상. ALB 장애나 IAM 거부로 바꾸어 기록하지 않음. 후속 listener 조회·PDB 생성 결과와 구분 |
| `image(20261201-012432).png`, `012617` | Green 기존 Pod 종료 중 `0/1 Error`, 새 Pod가 Pending→ContainerCreating→Running→`1/1` | 기존 Pod의 종료 상태와 대체 Pod의 Ready 결과를 함께 기록. 원인 미확인 Error를 EFS 자격 증명 문제로 단정하지 않음 |
| `image(20261201-014220).png`, `014757` | `kubectl top nodes`: `Metrics API not available` | 해당 시점의 CPU·메모리 사용량 조회 불가. 이후 복구 출력이 확보되지 않았으면 해결 완료로 쓰지 않음 |
| `image(20261201-015940).png` | `kubectl drain ... --ignore-daemonsets --dry-run=server`가 EFS CSI controller Pod의 local storage 때문에 거부됨 | **서버 dry-run** 실패다. 실제 drain 완료나 EFS 인증 실패의 증거가 아님. 후속 교체 관측에서는 노드가 이미 SchedulingDisabled이고 앱 Pod가 비워져 있음 |

실제 화면: [루프백 결함 주입 검출](../evidence/1201-local-fault-injection-detected-masked.png), [drain 서버 dry-run 차단](../evidence/1201-drain-dry-run-blocked-masked.png). 실제 성공 화면을 생성하지 않고 원본 캡처의 민감 부분만 제거했다.

## 3. 워커 교체: 명령·순서·시계열

전체 실제 조회 명령·출력은 [워커 관측 로그](../verification/1201-worker-nodes.log), 원래 HTTP 표본은 [294행 CSV](../verification/1201-worker-https.csv)에 있다. CSV는 텍스트 `(2)`에서 연속된 원문 행을 직접 추출했으며 성공 행을 새로 생성하지 않았다.

당시 사용자는 노드별 Pod 목록으로 교체 대상을 확인하고, `/health`와 `/notices`에 반복 요청을 보내 CSV를 기록한 뒤 약 5초 간격으로 노드 상태를 조회했다. 대상에는 앱 Pod 없이 `aws-node`, `efs-csi-node`, `eks-pod-identity-agent`, `kube-proxy`의 DaemonSet Pod만 있었다. **원문에 없는 오전 drain 완료 명령은 이 절차에 추가하지 않는다.**

| 관측 | UTC | 한국 시각 | 의미 |
| --- | --- | --- | --- |
| HTTP 표본 시작 | 03:37:20 | 12:37:20 | 두 경로를 순차 관찰 |
| 교체 명령 직전 시작 마커 | 03:38:32 | 12:38:32 | 원본 `image(10).webp`의 START_TIME. API 요청 수락 시각은 아님 |
| 신규 2c 노드 첫 NotReady | 03:38:59 | 12:38:59 | node age 4s |
| 신규 2c 노드 첫 Ready | **03:39:10** | **12:39:10** | 시작 마커 후 **38초**, 약 5초 간격의 첫 관측값 |
| 기존 대상 첫 NotReady | 03:39:44 | 12:39:44 | `NotReady,SchedulingDisabled` |
| HTTP 표본 종료 | **03:39:57** | **12:39:57** | 마지막 CSV 행 |
| 기존 대상 마지막 목록 존재 | 03:40:01 | 12:40:01 | 아직 삭제되지 않은 조회 |
| 기존 대상 첫 목록 제외 | **03:40:07** | **12:40:07** | 시작 마커 후 **95초**, 약 5초 간격의 첫 관측값 |

HTTP 결과는 `/health` 147개, `/notices` 147개, **합계 294/294 HTTP 200**이다. 다만 마지막 HTTP 표본은 기존 노드의 첫 목록 제외보다 **10초 먼저 끝난다**. 그러므로 “모든 교체·후속 재분산 구간에서 요청 손실이 없었다”는 결론까지 확장하지 않는다. 시계열의 38초·95초는 API 이벤트의 정밀 타임스탬프가 아니라 주기적 조회에서 처음 확인된 시간이다.

관련 원본 화면은 [ASG Unhealthy 지정 교체 요청](../evidence/1201-asg-replacement-request-masked.png), [새 노드 Ready 관측](../evidence/1201-worker-new-node-ready-masked.png), [이후 노드·HTTPS 확인](../evidence/1201-worker-final-ready-https-masked.png)에 있다. 나중의 단발 HTTPS 성공은 앞선 연속 표본이 끝난 이후의 모든 요청을 대신하지 않는다.

교체 뒤 두 AZ의 워커는 Ready였고 Blue·Green Deployment는 각각 2/2였다. 그러나 앱 Pod 4개는 기존 정상 2a 노드에 모여 있었다. 새 노드가 Ready라는 사실과 앱이 자동으로 두 AZ에 재분산되었다는 사실은 다르므로 다음 Descheduler 시험으로 분리했다.

## 4. PDB·Descheduler 선택과 실제 구성

두 슬롯의 replicas를 유지하면서 한 번에 한 Pod만 이동시키는 방향으로 시험했다. [PDB 원문](../infrastructure/1201-notice-pdb.yaml)은 `policy/v1`, 슬롯별 `minAvailable: 1`이며 실제 server dry-run·apply created·초기 allowedDisruptions 1이 캡처에 남아 있다. 이것만으로 별도의 PDB 차단 거부 시험까지 수행했다고 주장하지 않는다.

기존 main에 보존된 Green·PDB 원문과 이번에 추가 회수한 Blue 원문을 재사용한다. 다음 두 values는 API manifest가 아닌 Helm 입력이므로 기존 규칙대로 `.yaml.example` 확장자로 구분했다. 파일 내용을 재구성하지 않았다.

- [Green 시험 values](../infrastructure/1201-descheduler-green-test-values.yaml.example): `app: notice`, `slot: green`만 대상.
- [Blue 시험 values](../infrastructure/1201-descheduler-blue-test-values.yaml.example): `app: notice`, `slot: blue`만 대상.

두 입력에는 `nodeFit: true`, `minReplicas: 2`, 총합·노드별·namespace별 최대 eviction 1, `DoNotSchedule` topology spread만 대상, `topologyBalanceNodeFit: true`가 들어 있다. 시험 대상을 namespace와 슬롯으로 좁히고 한 번에 이동 가능한 수를 제한한 실제 설정이다. 기술 선택 이유에 대한 별도 의사결정 문서는 확보하지 못했으므로 이 목적을 사용자가 별도로 확정한 설계 근거로 인용하지 않는다.

저장된 파일은 **`dry-run: true`, `suspend: true`**다. 실제 단발 시험은 Helm CLI의 `--set cmdOptions.dry-run=false --set suspend=true`로 덮어쓴 후 CronJob에서 수동 Job을 만들어 실행했다. 파일만 읽어 dry-run 결과라고 판단하거나, 반대로 이 파일을 최종 예약 운영 구성이라고 보아서는 안 된다.

### 실제 실행 순서

시간은 원문 `LAST DEPLOYED`와 Job 로그를 KST로 정리했다. 시각이 없는 조회에는 실행 시각을 덧붙이지 않았다.

| 시각 KST | 실제 단계 | 결과·제한 |
| --- | --- | --- |
| 14:24:47 | chart 0.37.0 설치, revision 1 | deployed; `*/5 * * * *`, suspended, active 0 |
| 14:25:08 | 첫 dry-run Job | totalEvicted 0 |
| 14:28:41~14:28:53 | revision 2, v6 로그 dry-run | totalEvicted 0 |
| 14:32:55~14:33:06 | `PodsWithoutPDB` extra protection 제거 후 revision 3 dry-run | 여전히 totalEvicted 0. 이 변경만으로 문제가 해결되었다고 쓰지 않음 |
| 14:37:02~14:37:32 | Green 전용 values, revision 4, 실제 eviction 수동 Job | eviction API `201 Created`, Green Pod 1개 eviction, totalEvicted 1, Job Complete |
| 14:38:01 | 기존 values로 revision 5 복원 | dry-run=true, suspend=true |
| 다음 텍스트 시작의 조회 | Green 교체 Pod Ready 대기 | condition met; Green 2/2; PDB allowedDisruptions 1 |
| 14:45:05~14:45:45 | Blue 전용 values, revision 6, 실제 eviction 수동 Job | eviction API `201 Created`, Blue Pod 1개 eviction, totalEvicted 1, Job Complete |
| 14:46:09 | 기존 values로 revision 7 복원 | dry-run=true, suspend=true |

각 eviction 직후 새 Pod는 신규 2c 워커에 배치되었고 준비 중에는 해당 Deployment가 일시적으로 1/2, PDB allowedDisruptions가 0이었다. Green은 다음 원문에서 실제 Ready·2/2로 복구된다. **Blue의 이 텍스트 마지막 상태는 아직 1/2**이므로 이후 2/2·양 AZ 분산 완료나 예약 CronJob 운영 상태는 후속 화면 근거와 별도로 연결해야 한다. 텍스트만으로 후속 상태를 채우지 않았다.

실제 적용 명령은 [Descheduler 관측 로그](../verification/1201-descheduler-excerpts.log)에 원래 순서대로 있다. 최초 values를 만드는 터미널 텍스트에는 글자 중복·혼합이 있어 실행 가능한 완성 파일로 재작성하지 않았다. 반면 시험용 두 YAML은 `cat` 전문 53행을 각각 그대로 회수했다.

### 후속 캡처로 갱신한 최종 상태

오후 후속 원본을 확인해 위 텍스트 마지막의 Blue 1/2·suspend 상태를 다음과 같이 갱신했다. 아래 업로드 시각은 파일 메타데이터이며, 화면에 표시되지 않은 명령 실행 시각을 의미하지 않는다.

| 근거 | 실제 후속 확인 | 증명 범위 |
| --- | --- | --- |
| [최종 Pod·PDB·HTTPS](../evidence/1201-final-topology-pdb-https-masked.png), 원본 `image(20261201-061857).png`, 업로드 15:18:56 KST | 두 워커 Ready; Blue·Green 각각 2/2; 각 슬롯의 Pod가 2a·2c에 하나씩 Ready; 두 PDB minAvailable 1·allowedDisruptions 1; `/health`·`/notices` HTTPS 200 | 텍스트 마지막의 Blue 준비 중 상태에서 실제 정상·AZ 분산 상태로 갱신. 전체 운영 기간 무중단을 뜻하지 않음 |
| [CronJob 운영 설정](../evidence/1201-descheduler-schedule-masked.png), 원본 `image(20261201-062215).png`, 업로드 15:22:14 KST | `concurrencyPolicy: Forbid`, `--dry-run=false`, `--v=4`, `*/5 * * * *`, `Asia/Seoul`, `SUSPEND False`, `ACTIVE 0` | 예약 운영 설정을 실제 조회. `Forbid`만으로 외부 CI/CD 배포와의 공유 lock까지 구현됐다고 주장하지 않음 |
| [성공 예약 Job 3개 조회](../evidence/1201-descheduler-three-runs-masked.png), 원본 `image(20261201-061805).png`, 업로드 15:18:04 KST | **06:00·06:05·06:15 UTC** 로그에서 각각 `totalEvicted=0`, `evictionRequests=0`; 조회 명령은 succeeded=1인 Job을 필터링 | 성공한 세 Job의 기록. 06:10 기록이 포함되지 않으므로 “5분 간격 연속 3회”나 누락된 시각의 실패·성공을 추정하지 않음 |
| [실제 Green·Blue eviction](../evidence/1201-descheduler-blue-green-evictions-masked.png), 원본 `image(20261201-062329).png` | 각각 한 Pod eviction이라는 이전 수동 시험 로그를 재조회 | 예약 정상 실행의 0 eviction과 수동 재분산 시험의 1 eviction을 구분 |

PDB 생성 화면은 [PDB dry-run·apply·조회](../evidence/1201-pdb-created-masked.png)에 있다. 최종 예약 운영 설정은 확인했지만 **그 최종 Helm values 전체 파일을 확보한 것은 아니다**. 저장한 두 시험 입력을 최종 운영 코드라고 재명명하지 않는다.

## 5. 오류·잔여 사항·팀 인계

실제 eviction의 `201 Created`와 Job Complete 뒤에도 event broadcaster에 `Unable to write event (may retry after sleeping)` / `context canceled`가 출력되었다. 이 종료 시점의 경고를 숨기지 않는다. 다만 해당 경고만으로 이미 확인된 eviction 성공을 실패로 뒤집거나 전체 제어 경로가 무오류였다고 단정하지 않는다.

CI/CD 담당의 별도 [12/1 HTTPS 인계](../../cicd/verification/1201-https-handoff.md)는 HTTPS·Ansible·Jenkins 검증과 운영 경계를 제공한다. 팀원 보고·팀원 실행 근거를 이우빈 개인의 전체 CI 구현 실적으로 계산하지 않는다. 이 문서의 9개 텍스트에는 Ansible 주체의 CronJob·Job·PDB 권한 성공 검증이나 CI/CD용 Role/RoleBinding 전문이 없다. 그 권한 인계는 후속 원문·팀 문서에서 확인해야 한다.

다음 작업은 확인된 증거의 빈틈을 대상으로 한다.

1. 실제 예약 운영 상태는 후속 화면으로 확인했다. 재구축 가능한 최종 Helm values 전체 원문을 추가 확보해 시험 입력과 구분해 관리한다.
2. CI/CD가 사용하는 실제 주체에서 필요한 CronJob·Job·PDB 조회/제어 권한을 검증하고 공유 lock·배포 중 suspend 정책과 맞춘다.
3. ASG 교체 요청 전부터 기존 노드 삭제 및 앱·Target Group 안정화 이후까지 HTTP 표본을 이어 기록하는 시험을 계획한다. 이번 294행 결과를 그 전체 구간 시험으로 재명명하지 않는다.
4. Metrics API 조회 불가의 최신 상태를 확인한다. CPU·메모리 관측 없이 정상 수치나 용량 여유를 만들지 않는다.
5. EFS 자격 증명 오류는 확보한 원문에 없으므로 이번 기록에 원인으로 추가하지 않는다. 별도 실제 오류가 확인될 때만 기록한다.

## 6. 출처와 수집 한계

실제 첨부 원본을 읽었으며 아래 시각은 **파일 업로드 메타데이터 KST**다. 메시지 시각·명령 실행 시각·대화 생성일과 구분한다. 대화의 원래 제목·메시지 시각은 일지의 검색 출처와 함께 대조해야 한다.

| 원본 파일 | 업로드 KST | 보존한 내용 |
| --- | --- | --- |
| 붙여넣은 텍스트(1)(6).txt | 09:59:33 | Green 환경변수 이름, rollout 이력, ECR 이미지 메타데이터 |
| 붙여넣은 텍스트(1)(7).txt | 10:04:16 | Jenkins job 정의·파라미터·기존 build 결과 조사 |
| 붙여넣은 텍스트(1)(8).txt | 12:40:52 | 워커 Ready·삭제의 실제 UTC 시계열 및 앱 편중 |
| 붙여넣은 텍스트(2).txt | 12:41:05 | HTTP 측정 명령·연속 294행·집계, 시작 전 대상 Pod |
| 붙여넣은 텍스트(1)(9).txt | 14:26:09 | Helm 설치·dry-run, 초기 policy |
| 붙여넣은 텍스트(1)(10).txt | 14:29:27 | v6 dry-run·policy 조회 |
| 붙여넣은 텍스트(1)(20261201-053407).txt | 14:34:06 | PodsWithoutPDB extra protection 제거 후 dry-run |
| 붙여넣은 텍스트(1)(20261201-053824).txt | 14:38:23 | Green values 전문·실제 eviction·복원 |
| 붙여넣은 텍스트(1)(20261201-054631).txt | 14:46:30 | Green Ready 확인·Blue values 전문·실제 eviction·복원 |

원본 텍스트가 아닌 화면 발췌·이후 팀 인계는 해당 절에 따로 표시했다. 오전 drain의 전체 성공 로그, 최종 운영 values, 전체 Terraform 소스, 전체 EC2 파일시스템을 확보했다고 주장하지 않는다. 이번 범위에서 조회되지 않은 작업을 미수행·실패로 단정하지 않는다.
