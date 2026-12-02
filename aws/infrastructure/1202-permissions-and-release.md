# 2026-12-02 DAY5 — Ansible 권한·HTTPS 전환·문의 알림 인계

[WORKLOG](../WORKLOG.md) · [원본·시각 색인](../verification/1202-source-index.md) · [공용 아키텍처](../../docs/architecture/README.md) · [IP·통신 허용표](../../docs/architecture/ip-plan.md)

## 목적·기술과 실행 범위

DAY4의 HTTPS 구성 이후, CI/CD 실행 주체가 필요한 리소스만 변경할 수 있는지 확인하고 Descheduler와 배포가 충돌하지 않도록 인계했다. AWS 담당은 EKS/IAM·Secret·외부 통신 기반과 실제 화면을 제공했고, Jenkins/Ansible 전환·복귀 및 guard 코드는 강찬영의 작업이다. 팀의 실제 실행 로그를 공동 인수 근거로 연결한다. 이번 문서 게시 과정에서 AWS 명령을 다시 실행하거나 권한을 추가하지 않았다.

공통 리전은 `ap-northeast-2`, namespace는 `notice`, Descheduler는 `kube-system`의 `smoke-descheduler`다. 공용 두 AZ 설계·기존 EKS/ALB/TLS를 그대로 따른다. 관리 EC2의 `ec2-user`와 Ansible EC2의 `ansadmin`을 구분하며, 실제 관리주소·계정 ID·역할 세션 식별자는 공개하지 않는다. 확인되지 않은 Terraform/IAM/RBAC 전문을 재작성하지 않았다.

## 1. 실제 Ansible 주체와 RBAC 재검증

09:13 업로드 화면에서 `ansadmin` 세션의 `aws sts get-caller-identity`가 `smoke-ansible-role`의 assumed-role을 반환하고, notice Pod 네 개가 Running·재시작 0임을 확인했다. 09:16 화면의 `kubectl auth can-i`는 `--as` impersonation 인자가 없는 실제 Ansible 세션이다. DAY4의 그룹 impersonation 결과와 구분한다. 업로드 시각은 실행 시각의 정확한 대체값이 아니다.

| 대상·동작 | 실제 결과 | 의미 |
| --- | --- | --- |
| `cronjobs.batch/smoke-descheduler` get·patch | yes 2건 | 지정 CronJob 조회 및 suspend 변경 가능 |
| `jobs.batch` get·list·watch | yes 3건 | 배포 전에 관련 Job 상태 관찰 가능 |
| `poddisruptionbudgets.policy` get·list, notice | yes 2건 | 자발적 중단 보호 상태 조회 가능 |
| `cronjobs.batch` 전체 patch | no | 이름 제한 없는 변경 차단 |
| 지정 CronJob delete | no | 삭제 차단 |
| `jobs.batch` create | no | 임의 Job 생성 차단 |

실제 화면의 명령 순서 중 RBAC 확인 부분은 다음과 같다. 이 블록은 원본에서 읽은 명령이며 이번 게시 작업의 실행 로그가 아니다.

```sh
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

근거: [STS·실행 Pod](../evidence/1202-ansible-sts-pods-masked.png), [허용 7건·차단 3건](../evidence/1202-ansible-rbac-allow7-deny3-masked.png), [예약 Job·PDB](../evidence/1202-descheduler-jobs-pdb-masked.png). 명시된 권한만 검증했으며 전체 IAM 최소권한·개인 임시 정책 회수 완료를 뜻하지 않는다.

## 2. IAM 시뮬레이션의 지역 context 보완

09:22 화면에서 `aws:RequestedRegion=ap-northeast-2`를 넣은 `elasticloadbalancing:ModifyListener` 평가를 확인했다. HTTPS 443 대상은 `allowed`, HTTP 80 대상은 `implicitDeny`, 두 결과 모두 `MissingContextValues=[]`다. 12/1에 지역 context 누락이 남았던 결과를 최신 조회로 보완한다.

근거: [443 allowed](../evidence/1202-iam-https-listener-allowed-masked.png), [80 implicitDeny](../evidence/1202-iam-http-listener-denied-masked.png). 포트별 리스너 매핑은 인접 원본 조회와 대조했으며 ARN은 제거했다. 이는 정책 시뮬레이션 결과다. 실제 HTTPS 변경·복귀 실행은 다음 팀 로그에서 별도로 확인한다.

## 3. HTTPS 실제 전환·자동 복귀와 Descheduler guard

[CI/CD 당일 검증 기록](../../cicd/verification/1202-final-release.md)의 실제 본시험 구간과 CSV를 읽었다. 테스트 앞부분의 mock `elapsed_s=0.00`은 실제 전환 시간이 아니다. 실패 조건은 합성으로 주입했지만 실제 ALB 라우팅 변경과 이전 버전 복귀를 확인했다.

| 시험 (KST) | 실제 결과 | 원본 |
| --- | --- | --- |
| 09:50~09:52 HTTPS ROLLBACK_TEST | Blue `1bf8322` → Green `c47bb89` 22.52초, 실패 주입 뒤 Blue 복귀 25.02초, 270/270 HTTP200 | [로그](../../cicd/verification/1202-https-rollback-excerpt.log) · [CSV](../../cicd/verification/1202-https-rollback-continuity.csv) |
| 10:22~10:24 guard 통합 ROLLBACK_TEST | suspend→idle→전환 23.38초→실패 주입→Blue 복귀 25.09초→원래 suspend=false 복원, 274/274 HTTP200 | [로그](../../cicd/verification/1202-guard-rollback-excerpt.log) · [CSV](../../cicd/verification/1202-guard-rollback-continuity.csv) |
| 10:48~10:56 DEPLOY_SWITCH | Green `9409522` Ready2/Healthy2 뒤 실제 전환 23.55초, 154/154 HTTP200, guard 복원 | [로그](../../cicd/verification/1202-deploy-excerpt.log) · [CSV](../../cicd/verification/1202-deploy-continuity.csv) |

세 CSV를 독립 재집계하면 `/health` 349건·`/notices` 349건, 합계 **698/698 HTTP200·PASS**다. 한 번의 698건 연속 시험이 아니라 세 시험의 합계다. 154건은 후보 준비 후 전환 표본이며 약 6분06초의 후보 준비 구간 전체를 포함하지 않는다. 23.55초를 오후 Blue `72c29ee` 배포 시간으로 재사용하지 않는다.

[PR #59](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/59)의 guard는 공유 flock, CronJob UID/원래 suspend 보존, 조건부 patch, 소유 Job이 없는 12초 안정 구간 확인(최대 120초), finally 원상복원을 연결한다. 정상 통합 실행·복원은 위 로그에서 확인됐다. 강제 kill·복원 실패·복구 마커 처리의 실환경 재현은 별도 남는다. node/HPA 조회 등 거부된 권한을 이유 없이 넓히지 않는다.

AWS2는 현재 HTTPS ALB 전환·복귀의 실제 공동 실행 근거를 갖췄으므로 [기존 점수 기준에 따른 판정](../../docs/progress/1202-aws-evidence-audit.md)에 연결한다. Jenkins/guard 전체 구현을 AWS 담당 개인 실적으로 적지 않는다.

## 4. 문의 → Slack의 AWS 연결

10:32 원본에는 `read -s`로 값을 받고 임시 파일로 Kubernetes Secret을 생성한 과정과 `Opaque`·data 1개 확인이 있다. Secret 값은 출력·저장하지 않았다. 10:42 화면에서 Blue/Green Deployment 각각 2/2, 네 Pod Running·재시작 0, `SLACK_WEBHOOK_URL` → `smoke-slack/SLACK_WEBHOOK_URL` 참조와 컨테이너 내 값의 존재 `OK`를 확인했다. 10:43에는 Pod의 `hooks.slack.com` 루트 302와 공개 `/health`·`/notices` 200을 확인했다.

근거: [Secret 생성](../evidence/1202-slack-secret-created-masked.png), [양 슬롯 주입 확인](../evidence/1202-slack-env-blue-green-masked.png), [외부 통신·공개 응답](../evidence/1202-slack-egress-public-health-masked.png). 루트 302는 실제 Webhook 메시지 전송 성공을 대신하지 않는다.

후속 최신 main [서버 PR #67](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/67)에는 AWS 운영 사이트 문의 #13의 **11:21 KST 실제 Slack 수신**이 추가됐다. 이준호가 접수 성공과 같은 문의의 수신을 직접 확인한 팀 기록이며, PR67은17:05:37 KST에 병합됐다. [서버 검증 기록](../../server/verification/1202-ops-check.md)과 [실제 수신 캡처](../../server/evidence/2026-12-02/1202-aws-contact-slack-masked.png)를 재사용한다. 앞선 CI/CD 문서 작성 당시의 수신 미확인 상태는 후속 공동 결과로 갱신한다. 앱 문의 수신, Lambda 비용 리포트, Budgets→SNS→Amazon Q 경보는 서로 다른 경로다.

## 현재 상태와 다음 인계

오후 최신 앱 상태는 [팀 최종 성능 기록](../../cicd/verification/1202-performance-final.md)의 Blue `72c29ee` 운영·Green `9409522` 대기다. 오전 Green 전환 상태를 최종 상태로 남기지 않는다. 성능·DB/Redis 연결 한도·CPU 관찰은 [AWS 분석](../operations/1202-performance-and-cpu.md)을 따른다.

- [Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11): 실제 Ansible 권한·현재 HTTPS 전환/복귀·guard 정상 복원은 보완. 개인 임시 IAM 회수, 최종 RBAC/운영 values 전문, 강제 종료 복원 시험과 지속 설정 검증은 후속이다.
- [Issue #56](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/56): Secret 참조·외부 통신·실제 문의 수신 근거 연결. 과거 요청 체크리스트나 타인 기록을 지우지 않는다.
- [Issue #45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45): 공용 메일/SNS/SQS 설계와 실제 Slack 경로 차이는 합의가 필요하다. AWS 문서에서 공용 요구사항을 임의 변경하지 않는다.
