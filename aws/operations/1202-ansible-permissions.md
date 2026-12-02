# 2026-12-02 DAY5 — Ansible 최소 권한과 배포 연동 확인

담당: **이우빈 · AWS**. CI/CD 담당의 HTTPS 전환·Descheduler guard가 필요한 범위에서 동작하도록 AWS IAM과 Kubernetes 권한을 확인했다. 실행 주체·정책 시뮬레이션·실제 배포 검증을 구분한다. 원문이 없는 IAM·RBAC 정책 파일을 실제 적용 코드처럼 재구성하지 않았다.

## 1. Ansible 세션·Kubernetes 권한

[09:13:34 KST 업로드 화면](../evidence/1202-ansible-sts-pods-masked.png)에서 Ansible EC2의 STS assumed-role과 `notice` Pod4개 `1/1 Running`, 재시작0을 확인했다. 계정·세션·Pod 식별자는 공개 사본에서 제거했다. 화면의 `ansadmin` 세션을 다른 관리자 세션의 권한과 혼합하지 않는다.

[09:16:28 KST 권한 화면](../evidence/1202-ansible-rbac-allow7-deny3-masked.png)은 다음 요청을 원래 순서대로 실행해 **허용7·차단3**을 확인한다.

```bash
kubectl auth can-i get cronjobs.batch/smoke-descheduler -n kube-system
kubectl auth can-i patch cronjobs.batch/smoke-descheduler -n kube-system

kubectl auth can-i get jobs.batch -n kube-system
kubectl auth can-i list jobs.batch -n kube-system
kubectl auth can-i watch jobs.batch -n kube-system

kubectl auth can-i get poddisruptionbudgets.policy -n notice
kubectl auth can-i list poddisruptionbudgets.policy -n notice

kubectl auth can-i patch cronjobs.batch -n kube-system
kubectl auth can-i delete cronjobs.batch/smoke-descheduler -n kube-system
kubectl auth can-i create jobs.batch -n kube-system
```

| 범위 | 결과 | 의미 |
| --- | --- | --- |
| 특정 Descheduler CronJob get/patch | yes2개 | guard가 대상 CronJob 상태를 읽고 변경할 수 있음 |
| kube-system Jobs get/list/watch | yes3개 | 소유 Job 종료 확인에 필요한 읽기 |
| notice PDB get/list | yes2개 | 배포 전 가용성 보호 설정 확인 |
| 전체 CronJob patch·특정 CronJob delete·Job create | no3개 | 명시한 범위의 불필요 권한 차단 |

이것은 검사한10개 요청의 결과다. `pods/exec`, HPA, node조회, 모든 Kubernetes API를 허용했다는 의미가 아니다. 오후 EFS 검증에서 다른 EC2 운영 세션이 수행한 `kubectl exec`·단발 Job 생성도 이 Ansible 역할에 같은 권한이 있다는 근거로 사용하지 않는다.

## 2. Descheduler·PDB 현재 상태

[09:16:56 KST 화면](../evidence/1202-descheduler-jobs-pdb-masked.png)에 Descheduler CronJob `*/5 * * * *`, `Asia/Seoul`, SuspendFalse, `dry-run=false`, 최근 Job3개 `Complete1/1`이 보인다. 두 애플리케이션 PDB의 minAvailable1·allowedDisruptions1도 확인된다. 이것은 실행·설정 상태이며 Pod 강제 종료나 AZ 장애 복구 실험을 했다는 증빙은 아니다.

CI/CD 담당은 이 권한을 사용해 Descheduler guard를 배포 흐름에 연동했다. 같은 팀 기록의 HTTPS 전환·복귀 실측은 [최종 릴리스 근거](../../cicd/verification/1202-final-release.md)와 [실제 HTTPS 로그](../../cicd/verification/1202-https-rollback-excerpt.log)를 따른다. 해당 guard 구현과 전체 CI/CD 배포를 AWS 담당 개인 실적으로 옮겨 적지 않는다.

## 3. Listener별 IAM 시뮬레이션

CloudShell형 프롬프트의 실제 조회 명령에서 `aws:RequestedRegion=ap-northeast-2` 문맥을 제공했다. `ROLE_ARN`, `HTTPS_ARN`, `HTTP_ARN`의 실제 값은 공개하지 않는다.

```bash
for LISTENER_ARN in "$HTTPS_ARN" "$HTTP_ARN"; do
  echo "===== $LISTENER_ARN ====="
  aws iam simulate-principal-policy \
    --policy-source-arn "$ROLE_ARN" \
    --action-names elasticloadbalancing:ModifyListener \
    --resource-arns "$LISTENER_ARN" \
    --context-entries \
      ContextKeyName=aws:RequestedRegion,ContextKeyValues=ap-northeast-2,ContextKeyType=string \
    --query 'EvaluationResults' \
    --output json
done
```

| 대상 | 실제 결과 | 근거 |
| --- | --- | --- |
| HTTPS Listener | `allowed`, `MissingContextValues=[]` | [09:22:38 업로드](../evidence/1202-iam-https-listener-allowed-masked.png) |
| HTTP Listener | `implicitDeny`, `MissingContextValues=[]` | [09:22:51 업로드](../evidence/1202-iam-http-listener-denied-masked.png) |

시뮬레이션 자체가 실제 리스너 변경은 아니다. 후속 CI/CD의 실제 HTTPS 전환·롤백 로그가 런타임 검증을 따로 제공한다. 실제 사용한 정책 전문·적용 명령·과거 실패 출력이 없는 부분은 추정하지 않는다.

## 4. 앱 Slack Secret 연동의 당일 증빙

| 시점은 업로드 KST | 확인된 작업 | 해당 화면의 한계 |
| --- | --- | --- |
| [10:32:45](../evidence/1202-slack-secret-created-masked.png) | `read -s`·임시파일로 Secret 생성, Opaque/data1 | webhook 값을 화면에 출력하거나 저장소에 게시하지 않음 |
| [10:42:50](../evidence/1202-slack-env-blue-green-masked.png) | Blue/Green Deployment2/2, 네 Pod Running·재시작0, `SLACK_WEBHOOK_URL`의 Secret 참조와 네 컨테이너 환경 변수 존재 OK | 값의 존재는 실제 앱 메시지 수신과 구분 |
| [10:43:23](../evidence/1202-slack-egress-public-health-masked.png) | Pod에서 Slack 도메인 루트 HTTP302, 공개 `/health`·`/notices` HTTP200 | 이 화면 하나만으로 문의 알림 수신을 증명하지 않음 |

이 표는 오전 구성·연결 확인의 증명 범위다. 후속 서버 PR67의 [당일 검증 §4](../../server/verification/1202-ops-check.md)에서 AWS 운영 문의 #13의11:21 KST 실제 Slack 수신을 확인했다. 이 자료로 현재 상태를 갱신하며 오전 화면 자체의 증명 범위는 유지한다. 비용 Lambda의 Slack 성공·Budgets 수신은 앱 문의 알림과 별도 경로이며 [비용 알림 문서](1202-cost-monitoring.md)에 분리했다.

## 5. 인계와 미확인 범위

- 운영 담당은 Ansible 최소 권한·대상 Listener 범위를 유지한다. 사용 목적이 다른 관리자 세션의 권한을 그대로 추가하지 않는다.
- IAM/RBAC 원문 정책과 최종 적용본이 필요하면 실제 파일을 확보해 현재 결과와 연결한다. 현재 시뮬레이션과 can-i 성공 결과는 이미 확보한 자료다.
- 강제 종료 guard 복구 실험, 노드/AZ 장애 복구, 모든 API 허용 여부를 이번 성공 범위에 포함하지 않는다.
- webhook의 과거 노출에 대한 폐기·재발급 여부는 별도 근거가 있어야 완료로 기록한다. 실제 Secret·webhook 값은 공개하지 않는다.
