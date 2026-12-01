# 2026-12-01 · DAY 4 — HTTPS CI/CD 인계 및 운영 안정성 검증

기록 범위: 12/1 작업 및 사용자 제공 터미널/콘솔 캡처, AWS 담당 인계 메시지. 실측과 보고, 계획을 구분한다. 실제 신규 배포 및 트래픽 전환은 시행하지 않았다.

## 1. 목적 및 전체 구성

기존 HTTP 전용 release 실행기를 실제 HTTPS 443 환경으로 인계한다. AWS 인프라 복구와 앱 배포의 결합을 제거하고, 기존 Blue/Green·rollback·공유 lock·인증서 검증을 유지한다.

```mermaid
flowchart TD
 U[사용자] --> D[Cloudflare 부모 DNS]
 D --> R[Route 53 notice 서브도메인 위임]
 R --> A[ALB HTTPS 443 / ACM]
 A --> B[Blue 운영 100]
 A --> G[Green 후보 0]
 B --> DB[RDS / EFS]
 G --> DB
 G -. 후보 캐시 .-> C[Redis]
 GH[GitHub] --> J[Jenkins CI / Release]
 J --> E[ECR 이미지]
 J --> AN[Ansible 제어 호스트]
 AN --> K[EKS Blue Green]
 AN -. 승인된 전환 .-> A
 K --> B
 K --> G
 ASG[ASG 워커 교체] --> K
 DS[Descheduler / PDB] --> K
 J --> S[Slack]
```

HTTP 80은 HTTPS 443으로 301 redirect 전용. CI/CD는 443 기본 forward만 대상으로 하며, Pod port-forward는 loopback HTTP로 검사한다. 실제 서비스 주소 https://notice.smokess.men.

## 2. DNS 및 인증서 인계 — 직접 확인

- Cloudflare에서 smokess.men 구매·활성화. AWS 담당자가 notice 하위 도메인을 Route 53에 NS 4개로 위임.
- 최초 루트 도메인 smokess.men 및 www 조회에서 A 응답 없음. 권한 DNS에서도 SOA만 확인. ALB 직접 접속 시 루트 도메인으로 TLS hostname mismatch(curl 60).
- 인증서 SAN을 확인한 결과 notice.smokess.men 전용 Amazon 인증서. 루트 DNS나 인증서 결함이 아니라 검증 대상 주소가 잘못된 것이 원인이었음. 기존 위임을 변경하지 않고 올바른 URL 사용.
- 15:21 KST: DNS 응답, HTTP 301, HTTPS HTTP/2 200, /health 및 /version 성공, /notices HTML 목록 15건 표시. 인증서 검증 무시 옵션을 사용하지 않음.
- /health: status UP, db UP, storage UP, app haedeun-notice, version 1.1.0, color blue, commit 1bf8322.
- ALB 443 default forward Blue 100 / Green 0, stickiness disabled. 양 슬롯 각각 2/2; 워커 A/B에 Blue·Green 각각 1개 분산 확인. 두 AZ의 정확한 배치 및 장애 실측은 AWS 담당 보고와 구분.

재현 (Ansible, ansadmin):

```bash
dig notice.smokess.men +short
curl -I --max-time 10 http://notice.smokess.men
curl -I --max-time 10 https://notice.smokess.men
curl -fsS --max-time 10 https://notice.smokess.men/health
curl -fsS --max-time 10 https://notice.smokess.men/version
curl -fsS -o /dev/null -w '%{http_code}\n' https://notice.smokess.men/notices
kubectl get pods -n notice -o wide
kubectl get deployments -n notice
```

## 3. PR #52 — HTTPS 코드 전환

[PR #52](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/52) main 병합 성공, squash commit 2e5db77102323d832a47928c39f0cd2aa88f6b2e. 변경 6개 파일:

| 파일 | 변경 |
| --- | --- |
| cicd/ansible/notice-jsp-release.py | 80 redirect와 443 HTTPS 검증, 공개 URL TLS hostname/CA 확인, VERIFY 모드 |
| cicd/ansible/notice-redis-candidate.py | 운영 health 검사 443 전환 |
| cicd/ansible/notice-redis-benchmark.py | 운영 health 검사 443 전환 |
| cicd/jenkins/Jenkinsfile.notice-jsp-release | VERIFY 기본 선택 및 변경 승인 조건 유지 |
| cicd/ansible/test-notice-jsp-release.py | 신규 테스트 4개 |
| cicd/jenkins/NOTICE-JSP-RELEASE.md | 인계 및 재현 절차 |

기존 forward 가중치 검증, TG/IP 대조, lock, 백업, 동시 변경 방지, rollback 보존. 공개 URL의 HTTPS 검증을 생략하지 않는다. 기존 HTTP 전용 정적 잡은 실행 금지.

PR check #118, CI/CD offline tests #29, Secret scan #346 모두 성공 (PR head c341fa85).

## 4. Ansible 실제 VERIFY — 성공

15:26 KST 사용자 캡처. PR 브랜치를 별도 임시 경로에 clone한 뒤 실행했다. 이제 main에 병합되어 아래 명령으로 재현 가능.

```bash
WORKDIR=$(mktemp -d "$HOME/smoke-https.XXXXXX")
git clone --depth 1 -b main https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke.git "$WORKDIR"
cd "$WORKDIR"
python3 cicd/ansible/test-notice-jsp-release.py
flock -n /opt/devops/.notice-cd.lock python3 cicd/ansible/notice-jsp-release.py VERIFY
```

정제한 실제 출력 발췌:

```text
Ran 12 tests in 0.038s
OK
PUBLIC HTTPS endpoint=notice.smokess.men
ACTIVE=blue CANDIDATE=green
SLOT blue READY=2 HEALTHY=2 COMMIT=1bf8322 POD_HTTP=PASS
SLOT green READY=2 HEALTHY=2 COMMIT=c47bb89 POD_HTTP=PASS
HTTPS VERIFY SUCCESS: no deployment or routing mutation
```

단위 테스트 중 synthetic failure 및 mock rollback 메시지는 실제 장애가 아님. 예상 성공 문구를 쉘에 붙여 넣어 command not found가 발생했으나 실제 VERIFY 재실행 성공.

## 5. Jenkins 관리 접속 복구 — SSH Local Port Forwarding

외부 공인 IP:8080 직접 접속 실패. Jenkins EC2에서 systemctl active(running), Java 8080 LISTEN, localhost /login HTTP 200, UFW inactive 확인. 외부 8080 접근 실패 원인은 SG/학원망 등 후보이며 확정하지 않음. 서버 재시작·SG 변경 없이 MobaXterm SSH 터널로 접속 성공.

```text
PC browser localhost:18080
  -> MobaXterm local port forwarding / existing SSH key
  -> Jenkins EC2 TCP22 (encrypted)
  -> remote 127.0.0.1:8080
```

MobaXterm Tunneling > New SSH tunnel > Local port forwarding, local 18080, remote 127.0.0.1:8080, SSH server 기존 Jenkins 호스트 / ubuntu / 22. Save 후 터널 목록의 키 설정에서 기존 PEM 선택, 실행 후 http://localhost:18080. 로컬 포트는 루프백 접근으로 제한 권장. Jenkins 자체 로그인은 별도 필요. Poll SCM은 외부 inbound 8080에 의존하지 않음.

```bash
# Jenkins 호스트에서만 실행
hostname
systemctl is-active jenkins
ss -lntp | grep ':8080'
curl -sS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8080/login
ufw status
```

실제 Jenkins 2.580.3. ansadmin 계정에서 sudo를 실행한 오류는 호스트 선택 오류였으며 권한 변경하지 않음.

## 6. Jenkins HTTPS VERIFY — 실제 SUCCESS

전역 환경 변수 NOTICE_AUTO_DEPLOY=false, NOTICE_AUTO_PUBLISH=true 확인. CI Job Poll SCM 및 최신 #36 성공 화면, Docker/ECR 수동 파라미터 기본값 false 유지. PR #52 병합 후 기존 Release Job의 RELEASE_MODE 선택지 첫 줄에 VERIFY 추가. ROLLBACK_TEST / SWITCH / DEPLOY_SWITCH는 유지. VERIFY 선택, CONFIRM_TEST_TRAFFIC_CHANGE 미체크, 후보 commit/tag/digest 공란.

실제 Jenkins 실행 (사용자 콘솔 15:42:36~15:42:58 KST, 약 22초):

```text
Checking out Revision c39c3a6 (refs/remotes/origin/main)
Ran 12 tests in 0.038s
OK
15:42:42 PUBLIC HTTPS endpoint=notice.smokess.men
15:42:45 ACTIVE=blue CANDIDATE=green
15:42:50 SLOT blue READY=2 HEALTHY=2 COMMIT=1bf8322 POD_HTTP=PASS
15:42:56 SLOT green READY=2 HEALTHY=2 COMMIT=c47bb89 POD_HTTP=PASS
15:42:57 HTTPS VERIFY SUCCESS: no deployment or routing mutation
Archiving artifacts
Recording fingerprints
15:42:58 Slack 발송 성공
Finished: SUCCESS
```

Git tool NONE 경고는 기본 /usr/bin/git 2.43.0으로 checkout 성공. VERIFY는 라우팅/Deployment를 변경하지 않는다. 로그 및 fingerprint 저장, Slack 발송 성공. 연속 트래픽 샘플링은 실제 release에서만 수행하므로 이번에는 무중단 전환 표본이 아님. 실제 443 ModifyListener 권한 및 전환/rollback은 별도 시험.

## 7. AWS 담당 인계 및 Descheduler — 보고 vs 직접 확인

AWS 담당 보고: ASG 신규 워커 Ready 38초, 기존 노드 제거 95초, 교체 중 HTTPS 294/294 성공; Descheduler 0.37.0 및 Blue/Green PDB 구성; 신규 앱 배포 없이 2AZ 재분산, ALB Healthy 4/4, 각 Deployment 2/2, HTTPS 200; 5분 주기, 실행당 최대 Pod 퇴거 1개, 최근 예약 Job 3회 불필요한 퇴거 0건. 이 숫자는 담당자 보고이며 이번 기록에서 원본 장애 로그는 독립 대조하지 않았다. GNS3↔AWS VPN은 완료 증빙 미확인.

직접 확인: 최초 Pod 4개 한 워커 집중, 이후 두 워커에 각 Blue 1/Green 1 재분산 및 HTTPS UP. ASG는 노드 용량, Deployment는 Pod 수, Descheduler는 불균형 해소를 담당. 이전 EC2 ASG WordPress 방식은 인스턴스 초기화와 앱 기동이 결합; 현재는 노드 복구와 앱 분산 복구를 별도로 관리. 신규 앱 배포가 없어도 HA 복구가 가능해야 함.

15:55경 Ansible smoke-ansible-role로 CronJob/Job 전체 및 kube-system 조회, notice PDB 조회 Forbidden. 일반 can-i get/patch cronjobs, list/watch jobs, list PDB 모두 no. 정확한 Descheduler namespace/name 및 이름 한정 권한은 미확인. 두 워커 균등 분산과 /health UP 유지.

```bash
# 실제 리소스 이름과 namespace를 AWS 담당자에게 확인 후 실행
kubectl auth can-i get "cronjobs/$DESCHEDULER_NAME" -n "$DESCHEDULER_NS"
kubectl auth can-i patch "cronjobs/$DESCHEDULER_NAME" -n "$DESCHEDULER_NS"
kubectl auth can-i list jobs -n "$DESCHEDULER_NS"
kubectl auth can-i watch jobs -n "$DESCHEDULER_NS"
kubectl auth can-i list poddisruptionbudgets -n notice
```

제안: 해당 이름의 CronJob get/patch만, 해당 namespace Job get/list/watch, notice PDB get/list를 기존 smoke-deployers에 Role/RoleBinding으로 제공. 전체 관리자·Secret 추가 권한 불필요. RBAC만으로 patch 필드를 suspend에 한정할 수 없으므로 권한 범위 및 변경 통제 별도 검토. 개인 임시 AmazonEKSSecretAdminPolicy 회수 요청(실제 회수 미확인).

## 8. 후속 운영 설계 (미구현·미실행)

공유 lock 획득 → Descheduler 기존 suspend 값 기록 → 필요 시 suspend=true → 실행 중 Job 종료 및 Pod 안정화 확인 → 후보 배포/443 전환 또는 실패 rollback → Pod Ready/TG Healthy/HTTPS 검사 → 기존 suspend 상태 복원 → 알림 및 lock 해제. 이미 실행 중 Job은 suspend로 종료되지 않는다. 강제 종료·호스트 장애, 외부 동시 변경, 누락 스케줄 재실행을 고려한 수동 복구 및 감시 필요. CronJob/PDB 실제 설정, 정확한 RBAC, IAM 443 ModifyListener 권한을 먼저 확인. Redis 도구 등 다른 변경 작업과의 일관성 검토. 오늘 이 자동화는 구현하지 않았음.

## 9. 남은 작업 및 종료 상태

| 항목 | 상태 |
| --- | --- |
| HTTPS 실제 Ansible 및 Jenkins VERIFY | 완료 |
| GitHub PR52 및 테스트 | 완료 |
| Descheduler 충돌 방지 | RBAC/리소스 이름 인계 대기 |
| HTTPS 실제 신규 배포·전환·자동 롤백 | 미실행 |
| Redis | 11/30 Green HIT 100/100 평균 15.61ms P95 51.46ms, 격리 fallback 4/4. 동일조건 OFF/ON·AWS 글쓰기 무효화·운영 전환 미완료 |
| CloudFront FILE_BASE_URL | 앱 연동 및 실제 검증 미완료 |
| 자동 운영 handoff | false 유지, 재개 미실행 |
| 개인 SecretAdmin 권한 | 회수 확인 필요 |

운영 Blue 1bf8322, Green c47bb89 후보 유지. 새로운 실측은 기존 CI/CD 이정표의 근거 보강이며 별도 추가 점수로 임의 산정하지 않는다. 공개 저장소에는 원본 캡처 대신 민감정보 제거한 실제 로그 발췌를 기록한다. 비밀번호/쿠키/키/내부 IP/계정 ARN/웹훅 원문 제외.
