# 2026-11-30 DAY3 · 모니터링, 비용과 운영 알림 인계

[← AWS 현황](../README.md) · [상세 작업일지](../WORKLOG.md) · [DAY3 원본·시각·근거 색인](../verification/1130-day3-evidence.md) · [기존 화면 발췌](../verification/1130-observed-results.log) · [DAY2](1127-sync-and-handoff.md)

기존 [DAY3 게시 PR #48](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/48)의 운영 기록을 같은 경로에서 보완했다. 저장된 구성·실제 실행·팀원 수신 자료를 연결하고, 생성 전 화면이나 불완전한 출력으로 확정할 수 없는 항목을 명확히 구분한다.

## 목적과 수집 범위

ALB 대상 수·5xx, EKS 워커 용량, RDS 상태를 한 화면에서 관찰하고 장애·정상 복구 알림을 운영 채널까지 전달하는 것이 이번 작업의 목적이다. 비용은 저장된 예산 조건과 실제 사용 보고서를 함께 남겨, 예상과 관측값을 비교할 수 있게 했다.

이 문서는 프로젝트 대화에 사용자가 제공한 **실제 터미널·콘솔 이미지**, 회수한 사용자 결과 및 저장소의 팀원 수신 증거를 대조한 기록이다. 이번 GitHub 정리 과정에서 AWS에 다시 접속해 실행한 결과가 아니다. 생성 전 입력 화면, 저장 후 설정, 명령 실행 결과, 알림 수신을 구분한다. 이미지 파일명의 숫자나 첨부 업로드 시각을 실제 명령 실행 시각으로 간주하지 않는다. 아래의 정확한 상태 변경 시각은 AWS 이력 출력에 있는 UTC를 KST로 변환한 값이다.

- AWS 리전: `ap-northeast-2`. 초기 설정 화면의 EC2 셸 사용자는 `ec2-user`, 이후 SNS 연결·시험은 CloudShell 셸이다. 실제 관리 주소와 계정·리소스 식별자는 공개 자료에서 제거했다.
- 사용 기술: AWS CLI, CloudWatch, EKS Managed Node Group/Auto Scaling, SNS, Amazon Q Developer in chat applications, AWS Budgets, Cost Explorer. SNS 설정 보완에는 화면에서 `jq` 사용을 확인했다.
- 해당 셸의 AWS CLI·jq 버전과 실행 주체의 전체 IAM 정책은 이번 원본에서 확인되지 않았다. 이전 팀원 도구 버전을 이번 CloudShell 버전으로 옮기지 않는다.
- 원문 `dashboard.json`, SNS 변경 전 `before.json`, 입력 스키마 `schema.json`, 변경용 `update.json` 전체 파일은 확보하지 못했다. 화면에 보이는 명령과 결과를 문서화하며 원본 스크립트 파일로 재구성하지 않는다.

## 1. CloudWatch 경보 7개

실제 등록 명령, 저장된 경보 상세와 `describe-alarms` 출력에서 확인한 값을 정리했다. 초기에는 일부 경보가 `INSUFFICIENT_DATA`였고, 이후 조회에서는 7개 모두 `OK`였다. 최신 공개 캡처 원본의 업로드 시각은 **17:14:45 KST**이며, 그 시각 자체가 경보 평가 시각은 아니다.

| 경보 | 지표·통계 | 조건 | 주기·평가 | 확인 근거 |
| --- | --- | --- | --- | --- |
| `smoke-blue-healthy-low` | `AWS/ApplicationELB` / `HealthyHostCount`, Minimum | 저장 후 임계치2, 비교 연산자 미확보 | 60초, 저장 후 평가 횟수 미확보 | CLI에서 Minimum·60초·임계치2 확인. `<2`·2/2는 생성 전 입력·미리보기값이며 저장 후 확정값으로 쓰지 않음 |
| `smoke-green-healthy-low` | `AWS/ApplicationELB` / `HealthyHostCount`, Minimum | 2 미만 | 60초, 2/2 | 저장된 경보 세부 정보와 후속 CLI. 누락 데이터는 missing |
| `smoke-alb-5xx` | `AWS/ApplicationELB` / `HTTPCode_ELB_5XX_Count`, Sum | 1 이상 | 60초, 1/1 | 실제 `put-metric-alarm` 명령. 누락 데이터는 notBreaching |
| `smoke-target-5xx` | `AWS/ApplicationELB` / `HTTPCode_Target_5XX_Count`, Sum | 1 이상 | 60초, 1/1 | 실제 `put-metric-alarm` 명령. 누락 데이터는 notBreaching |
| `smoke-asg-capacity-low` | `GroupInServiceInstances` | 임계치2 | 60초, 평가 횟수 미확보 | 저장 후 CLI에서 이름·지표·주기·임계치·OK 확인. 비교 연산자·통계·평가 횟수를 다른 경보에서 추정하지 않음 |
| `smoke-rds-cpu-high` | `AWS/RDS` / `CPUUtilization`, Average | 80% 이상 | 300초, 2/2 | 실제 등록 명령과 CLI. 누락 데이터는 missing |
| `smoke-rds-storage-low` | `AWS/RDS` / `FreeStorageSpace`, Minimum | 2 GiB 미만, 2,147,483,648 bytes | 300초, 2/2 | 실제 등록 명령과 CLI. 누락 데이터는 missing |

Blue의 생성 전 조건 화면과 Green의 저장 후 상세 화면은 증거 수준이 다르다. Blue는 이후 CLI에서 확인된 필드만 확정하고, Green은 저장된 상세에서 `<2`·2/2·missing까지 확인했다. 초기 조회의 RDS 두 경보는 `INSUFFICIENT_DATA`였지만 최신 실제 조회는 `OK`다. 처음의 데이터 부족을 현재 장애나 미구축으로 남기지 않았다. 반대로 `OK`라는 상태만으로 실제 부하·장애를 발생시켜 임계치를 시험했다고 쓰지 않는다. RDS CPU 임계치는 원본 이미지의 **80**이며 OCR 오인식 숫자는 채택하지 않았다.

**증빙 1 — 최신 경보 상태:** [경보 7개 OK](../evidence/1130-cloudwatch-seven-alarms-masked.png). 경보 조회 결과를 증명하며, 개별 장애 시험이나 SNS·Slack 수신을 단독으로 증명하지 않는다.

## 2. ASG 지표 수집과 워커 정상 상태

EC2 셸에서 EKS 노드 그룹의 ASG 이름을 조회한 뒤 다음 실제 명령으로 지표 수집을 요청했다. `ASG_NAME`은 그 조회 결과를 담은 변수이며 실제 값은 공개하지 않는다.

```bash
aws autoscaling enable-metrics-collection \
  --region ap-northeast-2 \
  --auto-scaling-group-name "$ASG_NAME" \
  --granularity 1Minute \
  --metrics \
  GroupMinSize \
  GroupMaxSize \
  GroupDesiredCapacity \
  GroupInServiceInstances \
  GroupPendingInstances \
  GroupTerminatingInstances \
  GroupTotalInstances
```

이후 조회 중 `ASG_NAME`이 빈 문자열인 실행에서 `Invalid length for parameter AutoScalingGroupNames[0]`가 발생했다. 그 실패는 별도 경과로 남긴다. 최신 화면에서는 ASG를 지정한 실제 조회가 성공했고 **Min=2, Max=3, Desired=2, 인스턴스 2개 모두 InService·Healthy**를 확인했다. 마지막 조회에서 모든 환경 변수·이전 셸 세션까지 수정됐다는 뜻은 아니다.

**증빙 2 — ASG 현재 용량:** [두 인스턴스 Healthy](../evidence/1130-asg-two-healthy-instances-masked.png), 원본 업로드 **17:14:32 KST**. 이 화면은 정상 상태의 용량과 인스턴스 상태이며, 워커를 중단한 뒤 새 워커가 생긴 과정이나 소요 시간을 보여 주지 않는다.

같은 후속 수집의 `image(20261130-081410).png`에서는 노드 2개 Ready·Kubernetes `v1.37.1-eks-9adbfea`·AZ 2a/2c, Blue/Green Deployment 각각 2/2, Pod 4개 모두 1/1 Running·restart0·슬롯별 두 AZ 분산을 확인했다. `kubectl get pdb -n notice` 결과는 `No resources found in notice namespace.`다. [기존 실제 화면 발췌](../verification/1130-observed-results.log)의 정상 상태를 보존하며, 장애 시험 전 PDB 정책과 팀 배포·롤백 일정을 협의해야 한다.

## 3. CloudWatch 대시보드

실제 `smoke-monitoring` 대시보드에서 제목 위젯·경보 상태 위젯·지표 위젯 9개, 총 **11개 위젯**을 확인했다. 원본에는 UTC 시간대와 3시간 범위가 표시된다.

| 위젯 | 실제 확인 범위 |
| --- | --- |
| 제목·경보 상태 | 제목과 경보 7개 OK |
| ALB Healthy Hosts | 정상 대상 수 그래프 |
| HTTP 5xx Errors | **사용 가능한 데이터가 없음**. 오류가 정확히 0건이라는 실측으로 바꾸지 않음 |
| ALB Request Count | 요청 수 시계열 |
| Target Response Time | Average·p95 시계열. 별도의 동일 조건 성능 비교 시험은 아님 |
| ASG Capacity | Desired/InService와 Pending/Terminating 지표 |
| EC2 Worker CPU | 워커 2개의 CPU 시계열 |
| RDS CPU / Free Storage / Database Connections | CPU, 가용 저장 공간과 연결 수 시계열 |

**증빙 3 — 실제 대시보드:** [11개 위젯](../evidence/1130-cloudwatch-dashboard-masked.png), 원본 업로드 **12:21:01 KST**. 원본에 `Managed by dashboard.json` 문구가 있지만 그 파일의 본문을 확보했다는 뜻은 아니다. 정상 상태 관찰은 확인했고, 부하·워커 장애를 유발한 뒤 지표가 어떻게 변했는지는 별도 시험 대상이다.

## 4. 경보 → SNS → Amazon Q → Slack

### 구성과 담당 구분

이준호가 SNS 주제 `smoke-alerts`와 Amazon Q 채널 연결을 맡고, 이우빈이 CloudWatch 경보의 알림 동작을 연결했다. 준호의 **14:56 Amazon Q 테스트 수신**과 우빈의 **15:04 실제 경보 상태 변경 전달 시험**은 서로 다른 시험이다. 팀원 작업을 우빈 개인 구현 실적으로 합치지 않는다.

공통 아키텍처의 이전 SNS→SQS→메일 경로와 실제 Slack 통합의 차이는 이미 [Issue #45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45)에 기록되어 있다. [Issue #29](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/29)의 기존 요청은 이력으로 보존하며, 공용 요구사항·타인 점수·네트워크 범위를 이번 AWS 정리에서 임의로 바꾸지 않는다.

### 실제 연결 순서와 증거 수준

「CloudWatch 경보 테스트」의 14:32:57 KST 사용자 결과 회수에서는 경보 7개가 OK·ActionsEnabled=true였지만 AlarmActions·OKActions가 빈 배열이고 당시 SNS 목록도 없었다. 이 초기 상태를 아래 연결 후 결과로 갱신하되, 이미 확인된 경과는 [DAY3 근거 색인](../verification/1130-day3-evidence.md)에 보존한다.

1. `describe-alarms`로 경보를 읽어 `before.json`에 저장하고 `jq`로 7개 존재를 확인하는 과정이 화면에 있다.
2. `put-metric-alarm --generate-cli-skeleton input`으로 허용 입력 필드를 가져온 뒤 기존 경보 필드를 보존해 SNS 주제를 `AlarmActions`와 `OKActions`에 추가했다. 배열의 기존 값과 주제를 합친 후 `unique`로 중복을 제거하는 화면이다.
3. `put-metric-alarm --cli-input-json "$config"`를 반복한 결과, 경보 **7개 이름 각각에 “SNS 연결 완료” 출력**이 있다.
4. 변경 후 `describe-alarms` 캡처에는 ALB 5xx·ASG·Blue·Green **4개 항목**의 `ActionsEnabled=true`와 두 Actions 배열의 SNS ARN이 직접 보인다. 나머지 3개의 최종 JSON은 화면 밖이므로 “7개 최종 JSON 전문을 모두 대조했다”고 쓰지 않는다.
5. 아래 상태 변경과 Action 이력, 팀원의 실제 Slack 수신 화면을 대조했다. 공개 문서의 실제 SNS ARN은 `SNS_TOPIC_ARN` 등 변수로 치환한다.

### 실제 실행 명령 발췌

다음은 CloudShell 원본에서 읽은 두 상태 변경 명령이다. 당시 실행 기록이며 이번 게시 과정에서 재실행하지 않았다.

```bash
aws cloudwatch set-alarm-state \
  --region ap-northeast-2 \
  --alarm-name smoke-alb-5xx \
  --state-value ALARM \
  --state-reason "SMOKE 프로젝트 Slack 장애 알림 연동 시험"

aws cloudwatch set-alarm-state \
  --region ap-northeast-2 \
  --alarm-name smoke-alb-5xx \
  --state-value OK \
  --state-reason "SMOKE 프로젝트 Slack 정상 복구 알림 연동 시험"
```

실제 확인에는 `describe-alarms`와 `describe-alarm-history`의 `StateUpdate`·`Action` 유형을 사용했다.

| 확인 단계 | 원본 UTC, 2026-11-30 | 변환한 KST |
| --- | --- | --- |
| OK → ALARM 상태 변경 | 06:04:32.417 | 15:04:32.417 |
| SNS action 성공 | 06:04:32.460 | 15:04:32.460 |
| ALARM → OK 상태 변경 | 06:04:47.056 | 15:04:47.056 |
| SNS action 성공 | 06:04:47.090 | 15:04:47.090 |

Action 두 행에는 `Successfully executed action`이 표시됐다. 팀원 저장소의 [실제 수신 기록 §4](../../server/verification/1130-slack-alert-check.md)와 [Slack ALARM·OK 캡처](../../server/evidence/2026-11-30/1130-08-slack-cloudwatch-alarm-ok-masked.png)가 같은 15:04:32·15:04:47 사건의 수신을 보완한다. 이미 공개된 팀원 캡처를 링크하며 중복 이미지로 저장하지 않는다.

이 결과는 **CloudWatch 강제 상태 변경 → SNS → Amazon Q → Slack 알림 전달**을 증명한다. 실제 ALB 5xx 발생, 실제 장애 감지 시간, 실제 워커 복구 또는 모든 경보의 임계치 시험 완료를 증명하지 않는다. 이력에 남은 14:32경 시험과 15:04 SNS 연결 후 시험도 별개로 취급한다.

## 5. 예산 알림과 실제 비용

### 저장된 예산 조건

생성 중 입력 화면이 아니라 저장된 `smoke-monthly-budget`의 예산 내역과 알림 탭을 확인했다. 월 예산은 **US$20**, 시작일 `2026-11-01`, 종료일은 `-`로 표시되며 다음 3개 조건이다.

| 종류 | 저장된 조건 | 의미 |
| --- | --- | --- |
| 실제 비용 80% | 실제 비용 **US$16 초과** | 예산의 80%를 초과했을 때 조건 충족 |
| 예상 비용 100% | 예상 비용 **US$20 초과** | 예상 비용 기준으로 월 예산을 초과할 때 조건 충족 |
| 실제 비용 100% | 실제 비용 **US$20 초과** | 실제 비용 기준으로 월 예산을 초과할 때 조건 충족 |

**증빙 4 — 저장된 조건:** [예산 알림 3개](../evidence/1130-budget-alert-thresholds-masked.png), 원본 업로드 **16:13:11 KST**. 화면의 비교 연산은 `>`이며 `>=`로 바꾸지 않았다. 이 화면에서는 세 조건 모두 “초과되지 않음”으로 표시됐다.

예산 입력 단계에서 SNS ARN을 사용하는 화면은 있었으나, 그 입력 화면만으로 최종 구독자 설정 전체와 비용 메시지 수신을 확정하지 않는다. 실제 구독·비용 경보 전달을 확인할 때도 공개 기록에는 변수 이름만 남긴다.

앞선 저장된 예산 내역 원본 `image(20261130-071224).png`에는 월 누적 실제 비용 **US$0.00 / US$20.00**이 표시됐다. 이 표시를 실제 AWS 사용 비용이 0이라는 결론으로 쓰지 않는다. 또한 알림의 “작업 -” 표시는 자동 리소스 중지나 비용 제한 작업이 실행됐다는 증거가 아니다.

팀원 [11/30 검증 기록](../../server/verification/1130-slack-alert-check.md)에는 SNS 주제 정책에 budgets·costalerts 발행 허용을 추가했다는 내용이 있다. 하지만 **Budgets에서 발생한 실제 비용 경보의 Slack 수신은 미확인**이다. CloudWatch 강제 경보 수신 성공을 비용 경보 수신 성공으로 대체하지 않는다. 이번 원본만으로 비용이 임계치를 넘은 정확한 시각이나 알림 도착 예정 시각을 확정하지 않는다.

### Cost Explorer 관측값과 불일치

**증빙 5 — 실제 사용 보고서:** [Cost Explorer](../evidence/1130-cost-explorer-usage-masked.png), 원본 업로드 **16:33:28 KST**. 화면의 기간은 **2026-11-25~11-30**, 일별·서비스별 보고서다. **필터 1개가 적용된 것으로 표시되지만 필터 종류와 선택값은 확인되지 않았다.** 서비스별 그룹화와 서비스 필터 적용을 혼동하지 않는다.

| 항목 | 화면의 값 |
| --- | ---: |
| 총비용 | US$34.15 |
| 일일 평균 비용 | US$5.69 |
| 서비스 카운트 | 16 |
| 11/25 | US$0.60 |
| 11/26 | US$6.03 |
| 11/27 | US$9.62 |
| 11/28 | US$9.68 |
| 11/29 | US$8.23 |
| 11/30 | US$0.00, 추정 표시 |

행별 표시값은 화면의 반올림 수치이므로 그 합계로 표시된 총비용을 수정하지 않았다. 11/30 US$0.00도 해당 화면에서 수집된 값이며 “오늘 무료” 또는 확정 청구액 0이라는 뜻으로 사용하지 않는다. 일평균을 향후 월 예상 비용으로 단순 확대하지 않는다.

**같은 날 Budgets는 0.00, Cost Explorer는 34.15로 다르게 표시됐다. 원인은 아직 확정되지 않았다.** 두 화면의 기간, 비용 유형, 계정·서비스 필터, 크레딧·환불 포함 조건과 갱신 시점을 맞춘 뒤 비교해야 한다. 이 대조와 예산 알림 수신 확인을 후속 작업으로 남기며, 불일치가 있다는 이유로 예산을 올리거나 인프라를 임의로 중지하지 않았다.

## 6. Ansible 권한·관리 접근 상태 보존

`image(20261130-055507).png`의 실제 `ansadmin` 세션은 `aws sts get-caller-identity`와 `kubectl auth whoami`로 Ansible 역할 및 `smoke-deployers` 그룹을 확인한 뒤 다음 동작을 순서대로 검사했다. 계정·세션 식별자는 공개하지 않는다.

| 실제 검사 | 화면의 결과 | 확인 범위 |
| --- | --- | --- |
| `kubectl auth can-i patch deployments -n notice` | yes | notice Deployment patch 허용 |
| `kubectl auth can-i get pvc/smoke-attachments-pvc -n notice` | yes | 지정한 PVC 읽기 허용 |
| `kubectl auth can-i get secrets -n notice` | no | notice Secret 읽기 거부 |
| `kubectl auth can-i list pods -n kube-system` | no | 시스템 namespace Pod 목록 조회 거부 |
| `kubectl auth can-i delete nodes` | no | 노드 삭제 거부. namespace 범위가 아닌 리소스라는 경고도 출력 |

이 결과는 [기존 화면 발췌](../verification/1130-observed-results.log)에 있던 유효한 제한 범위를 보존한 것이다. `can-i`는 인가 판정이며 해당 객체의 실제 변경·삭제를 실행한 시험은 아니다.

후속 Redis 시험용 임시 Role·RoleBinding 삭제와 Ansible 주체의 exec·Secret 권한 `no`는 [인프라 기록 §5](../infrastructure/1130-cloudfront-and-access.md#5-임시-rbac-회수secretpod-eni)에 원문 명령과 주체를 구분해 연결했다. Terraform 측 관리 세션의 `yes`를 Ansible 회수 실패로 해석하지 않으며, 반대로 Ansible Kubernetes 권한 회수로 개인 IAM의 임시 EKS 권한까지 회수됐다고 주장하지 않는다.

관리 SG의 저장된 단일 /32 출발지 제한, 기존 SSH 세션 정보, Terraform 역할의 AdministratorAccess와 Boundary null도 [관리 SG·남은 IAM 기록](../infrastructure/1130-cloudfront-and-access.md#6-관리-sg와-남은-iam-권한)에 남겼다. 저장된 규칙과 기존 접속 세션만으로 변경 후 새 접속 시험 또는 전체 IAM 최소 권한 완료를 확정하지 않는다. IAM 사용자 위임은 요청 기록과 팀원의 작업 계정 사용 보고를 구분하며 생성 시각·전체 정책·인증 설정을 임의로 채우지 않는다.

## 7. Redis 협업 인계 보존

기존 운영 문서의 Redis 관찰을 보존한다. 실제 콘솔에는 Redis OSS 7.1.0, `cache.t3.micro`, primary 1개 Available, cluster mode off, Multi-AZ·자동 장애 조치 off, 저장 암호화와 전송 TLS required, 데이터 서브넷 그룹이 표시됐다. 같은 구성은 [기존 팀 캡처](../../cicd/evidence/2026-11-30/redis/1130-01-elasticache-masked.png)를 재사용한다.

TLS/AUTH, PING·SET·GET·TTL·DEL, Secret 주입 Pod 및 실제 Green 캐시·격리 FALLBACK 결과는 [CI/CD Redis 실측](../../cicd/verification/1130-redis-live-candidate.md)의 팀원 작업이다. 후속 Jenkins #28 및 124/124 표본은 서로 다른 시험의 합계다. Green ON 100/100 HIT(평균 15.61ms, P95 51.46ms), 격리 연결 오류 FALLBACK 4/4 HTTP200과 별도의 정상 HIT 4/4를 실제 Redis 전체 장애·동일 JVM 복구·정식 OFF/ON 개선율로 확대하지 않는다.

**Blue 운영 유지, Green Redis ON 후보 유지**라는 인계를 따른다. 자동 운영 전환·자동 배포 재개는 별도 확인 대상이다. 단일 노드 Redis 자체의 HA 완료를 주장하지 않으며, 원본 화면·최신 팀 실행·보안 그룹 대조와 임시 권한의 남은 확인은 [인프라 기록](../infrastructure/1130-cloudfront-and-access.md)에 연결한다.

## 8. 진행률과 다음 인계

기존 [진행률 기준](../../docs/progress/README.md)에 따라 ASG 정상 용량·실제 CloudWatch 구성·경보 전달 자료에 대한 **AWS4의 부분 구현 1점 판정**을 유지한다. 워커 한 대 중단 중 공지 조회·실패 수·회복 시점·ASG 대체 워커 준비 시간을 확보하지 않았으므로 **AWS4 verification은 등록하지 않는다**. 이번 변경은 기존 DAY3 게시의 근거 보완이며 추가 완료 점수를 만들지 않는다. 현재 공식 값은 [Issue #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)의 실제 집계로 확인한다.

1. **이우빈·강찬영:** 워커 장애 시험 전 운영 자동 배포와 시험 시간을 협의하고, 연속 요청 관찰 및 ASG 대체 준비 시간을 같은 시간축으로 수집한다. 정상 워커 2개 화면과 합성 롤백 시험을 이 결과로 재사용하지 않는다.
2. **이우빈·이준호:** 기존 Issue #45에서 AWS Slack 전달 확인과 Budgets 수신 미확인을 인계한다. 공용 알림 설계 변경은 팀 합의에 따른다.
3. **이우빈:** Budgets와 Cost Explorer의 비용 조건을 대조하고, 비용 알림의 실제 발생·SNS 전달·채널 수신을 확인한다. Blue·Green 중복 가동 시간과 워커 용량을 실제 비용 기록에 연결한다.
4. **이우빈·강찬영:** [Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)의 ALB HTTPS·인프라·앱 설정 인계를 이어 확인한다. CloudFront HTTPS와 ALB HTTPS는 따로 검증한다.
5. **꼭 필요한 미확보 자료:** Blue·ASG 경보의 미확인 세부 조건, 저장된 대시보드·경보 설정 원문, 실제 워커 장애 실측, 비용 조건 대조와 비용 경보 수신. 이미 확보한 7개 경보 화면·정상 ASG·SNS 성공 이력·Slack 캡처를 다시 요청하지 않는다.

전체 출처와 선별 수집 한계는 [DAY3 근거 색인](../verification/1130-day3-evidence.md)에 연결한다. 실제 계정 ID, 관리 주소, SNS ARN, ASG·인스턴스 식별자는 공개하지 않는다.
