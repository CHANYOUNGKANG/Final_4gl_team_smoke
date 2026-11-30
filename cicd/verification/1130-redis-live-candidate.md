# 2026-11-30 · Redis Cache-Aside / RDS Fallback 실제 EKS 검증

사용자 제공 AWS 콘솔·Jenkins #28·Ansible 실행 화면을 기반으로 작성한 정제 기록. 원본 캡처에 포함된 계정 ID, IAM ARN, 세션 식별자, IP, 내부 DNS, 관리 주소, 인증 토큰은 공개하지 않는다. 이 문서 작성 자체로 추가 AWS 작업을 실행하지 않았다.

## 목적과 구성
- 공지 목록의 첫 페이지(검색/분류 없는 10건)만 Redis Cache-Aside 적용. RDS MariaDB가 원본이고 EFS 첨부 경로는 유지.
- HIT: 캐시 응답, MISS: RDS 조회 후 TTL 60초 캐싱, FALLBACK: Redis 연결 오류 시 RDS 조회. 필터/페이지 변경은 BYPASS. 기본 OFF.
- 글 작성 DB commit 이후 generation marker를 변경하고 CAS로 이전 조회의 stale fill을 방지. 캐시 무효화 실패/구버전 작성/직접 DB 변경 시 TTL 내 stale 가능. 강한 일관성 보장 아님.
- Jedis pool, TLS/호스트명 확인, AUTH, connect/read 200ms, pool wait 100ms, 오류 후 Pod별 재시도 유예 10초. DNS/TLS 전체 지연 상한 아님. /health는 기존 DB/storage 기준.
- ElastiCache Redis OSS 7.1.0, node-based, cache.t3.micro, cluster mode off, primary 1개/replica 0개, Multi-AZ 및 자체 자동 failover OFF(비용 및 Fallback 시험 목적), IPv4, 데이터 서브넷 그룹, 6379, 저장/전송 암호화, TLS 필수, AUTH, 자동 백업 OFF(캐시는 원본 아님).
- AWS 담당자 보고: TCP6379 source는 실제 Blue/Green Pod ENI가 사용하는 EKS SG로 제한. 임시 pods/exec 권한 회수 및 차단 재검증. 개인 IAM SecretAdmin 액세스 항목 회수 여부는 미확인.

## 작업 순서와 문제 해결
1. ElastiCache Available 확인. EKS 테스트 Pod에서 TLS/AUTH PING PONG, SET NX EX60 OK, GET 일치, TTL52, DEL1, GET nil. 테스트 Pod 삭제. 인증 토큰을 문서에 저장하지 않음.
2. Ansible 역할은 pods/attach 및 pods/exec 부족, Secret 생성/patch 불가. 임시 exec 권한 협조 후 접속 성공. IAM Full Access와 Kubernetes RBAC는 별개. 개인 IAM EKS Access Entry에 namespace notice 범위 AmazonEKSSecretAdminPolicy를 임시 부여하여 VPC CloudShell 사용. kube-system service list Forbidden은 해당 리소스의 최소 권한 제한. localhost:8080 오류는 kubeconfig 경로를 명시해 해결. Secret already exists 확인 후 입력값 비교 실패로 기존 REDIS_PASSWORD만 patch; 새 Secret을 중복 생성하거나 Redis AUTH 자체를 변경하지 않음. 출력 없는 read로 토큰 입력. 기존 값 불일치의 원인은 확정하지 못함.
3. 실제 Secret 주입 시험: 일회성 redis:7.2-alpine Pod, automountServiceAccountToken=false, REDISCLI_AUTH=secretKeyRef smoke-redis-secret/REDIS_PASSWORD, redis-cli --tls PING 결과 PONG 및 Pod 삭제. exec 권한 불필요.
4. PR #42 앱 코드 및 테스트(격리 Redis 7.2/H2 TLS/AUTH, MISS/HIT, BYPASS, 무효화, FALLBACK, 재시작 후 회복), PR #43 후보 전용 도구, PR #44 측정 도구 병합. PR #42 최신 체크 4개 성공. AWS 담당자 후보 검증 동의. 앱 담당자 별도 GitHub 승인 기록은 당시 미확인; 사용자 지시에 따라 병합. 자동 운영 전환 false 유지.
5. Jenkins #28 16:45:09~43, SCM 자동 감지, commit c47bb8930abbcff68599511b1eae9f7cd21f6536, JUnit 16/16, Maven 9.110s, WAR, OCI revision/non-root 1500:1500, Docker H2, ECR Push 성공. 자동 handoff skipped. Immutable tag notice-c47bb8930abbcff68599511b1eae9f7cd21f6536-28, digest sha256:2cf462486cf26872eadc31e93952c1144e7b260e96128d31b28bc0ecff636b7c.
6. Green baseline/ON 배포: 기존 Blue 1bf8322 활성 유지, Green c47bb89 후보 Ready2/Healthy2. 공유 lock, ALB guard, ECR digest 확인, resourceVersion test 및 server dry-run, 비활성 슬롯만 patch. 새 Pod Ready 이후 기존 Target draining으로 출력 대기. 새 SSH 탭은 ubuntu로 접속하여 kubeconfig 없음 → sudo -iu ansadmin. DescribeTargetGroupAttributes 권한 부족은 속성 조회만 실패; 실제 배포 실패 아님. 기존 Target 제거 및 Healthy2 확인 후 자동 검사 완료.
7. Green ON benchmark 100건. 별도 ALB 미등록 Pod 두 개를 순차 생성하여 잘못된 Redis 주소 FALLBACK, 정상 주소 HIT 확인 후 각각 삭제. 기존 두 Deployment spec과 ALB routing 유지, 활성 앱 HTTP 검사 통과.

## 재현 명령 (승인된 기존 환경에서만)
```bash
sudo -iu ansadmin
# 안전한 로컬 checkout, Jenkins 아티팩트에서 COMMIT/TAG/DIGEST 입력
# REDIS_HOST는 AWS 콘솔의 primary DNS를 로컬 환경 변수로만 설정
python3 cicd/ansible/notice-redis-candidate.py baseline --commit "$COMMIT" --tag "$TAG" --digest "$DIGEST"
# plan 통과 및 승인 후 비활성 슬롯만:
python3 cicd/ansible/notice-redis-candidate.py baseline --commit "$COMMIT" --tag "$TAG" --digest "$DIGEST" --apply
python3 cicd/ansible/notice-redis-candidate.py enabled --commit "$COMMIT" --tag "$TAG" --digest "$DIGEST" --apply
# 동일 환경에서 PR #44 도구를 사용 (후보 상태 검증 완료 후)
python3 cicd/ansible/notice-redis-benchmark.py enabled --commit "$COMMIT" --per-pod 50 --output "$HOME/redis-on-$(date +%s).csv"
```
이 명령을 이미 검증된 현재 환경에서 불필요하게 다시 실행하지 않는다. 운영 스위치/자동 배포 재개 금지 상태 유지. 자세한 인계: [후보 도구](../ansible/NOTICE-REDIS-CANDIDATE.md), [성능 도구](../redis/README.md).

## 실제 표본
| 시험 | 표본 | 성공 | 실패 | 상태 |
| --- | ---: | ---: | ---: | --- |
| Green OFF | 8 | 8 | 0 | DISABLED |
| Green ON | 8 | 8 | 0 | HIT |
| Green ON benchmark | 100 | 100 | 0 | HIT |
| 격리 잘못된 주소 | 4 | 4 | 0 | FALLBACK |
| 별도 정상 설정 Pod | 4 | 4 | 0 | HIT |
| 합계 | 124 | 124 | 0 | 출력 표본만 |

```text
CANDIDATE ONLY PASS mode=baseline active=blue unchanged
CANDIDATE ONLY PASS mode=enabled active=blue unchanged
BENCHMARK PASS mode=enabled active=blue unchanged
ALL N=100 FAIL=0 AVG_MS=15.61 P95_MS=51.46
HIT N=100 FAIL=0 AVG_MS=15.61 P95_MS=51.46
TEST MODE: fallback
HTTP=200 CACHE=FALLBACK elapsed_ms=96.96
HTTP=200 CACHE=FALLBACK elapsed_ms=95.43
HTTP=200 CACHE=FALLBACK elapsed_ms=100.02
HTTP=200 CACHE=FALLBACK elapsed_ms=99.14
FALLBACK TEST PASS
TEST MODE: enabled
HTTP=200 CACHE=HIT elapsed_ms=77.17
HTTP=200 CACHE=HIT elapsed_ms=94.69
HTTP=200 CACHE=HIT elapsed_ms=96.01
HTTP=200 CACHE=HIT elapsed_ms=31.57
ENABLED TEST PASS
REDIS ISOLATED TEST COMPLETE
BLUE AND GREEN UNCHANGED
```

OFF smoke probe: 59.74,93.06,101.46,53.34,46.35,19.52,75.50,95.38 ms. ON smoke probe: 65.94,30.75,30.04,35.22,19.38,80.52,24.85,11.74 ms. 124건은 위 다섯 표본만 집계한 값이며 추가 사전/사후 health·bypass 검사는 포함하지 않았다.

## 한계 및 12/1 인계
- 실제 Redis 7.1/RDS를 사용하는 별도 앱 Pod에서 주소를 .invalid로 설정한 합성 연결 오류 시험이다. 전체 ElastiCache 중단 또는 동일 JVM 재접속 시간 측정 아님. 실제 Redis 서비스는 정상 유지.
- ON 100건은 두 Green Pod 순차 port-forward 왕복시간. 최대 처리량/정식 OFF 대비 성능 개선율/RDS 쿼리 감소량 아님. 원본 CSV는 Ansible 서버에 남아 있으며 미수집.
- OFF/ON 동일 조건 표본(100~1000건) 및 RDS 지표 수집, 실제 AWS 교차 Pod MISS→HIT/TTL/글쓰기 무효화 검증(승인과 데이터 정리 포함), 양 슬롯 설정/무효화 일치, 개인 IAM 임시 SecretAdmin 회수 확인, 운영 전환 및 자동 배포 재개 별도 승인.
- Blue 운영 유지, Green Redis ON 후보 유지. 단일 Redis 자체 HA를 구축했다고 표현하지 않는다.

![실측 결과 요약 — 원본 화면에서 확인한 수치로 재구성한 도식](../evidence/1130-redis-results-summary.svg)

![논리 구성도](../evidence/1130-redis-architecture.svg)

## 실제 마스킹 캡처
원본에서 결과 부분을 잘라내고 계정/내부 연결 식별자와 토큰 입력란을 불투명하게 삭제한 PNG 9장이다. 재구성 도식과 실제 캡처를 구분한다. 파일 Git blob SHA를 로컬 마스킹 파일과 대조했다.

### ElastiCache 7.1.0 단일 노드 Available, TLS 및 저장 암호화
![ElastiCache 7.1.0 단일 노드 Available, TLS 및 저장 암호화](../evidence/2026-11-30/redis/1130-01-elasticache-masked.png)

### TLS/AUTH PONG, SET·GET·TTL52·DEL1·GET nil 및 임시 Pod 삭제
![TLS/AUTH PONG, SET·GET·TTL52·DEL1·GET nil 및 임시 Pod 삭제](../evidence/2026-11-30/redis/1130-02-redis-commands-masked.png)

### Kubernetes Redis Secret patch 성공
![Kubernetes Redis Secret patch 성공](../evidence/2026-11-30/redis/1130-03-secret-patch-masked.png)

### Secret 주입 Pod PONG 및 삭제
![Secret 주입 Pod PONG 및 삭제](../evidence/2026-11-30/redis/1130-04-secret-pong-masked.png)

### Redis OFF 후보 8/8 HTTP200 및 Blue unchanged
![Redis OFF 후보 8/8 HTTP200 및 Blue unchanged](../evidence/2026-11-30/redis/1130-05-baseline-masked.png)

### 실제 Green ON 8/8 HIT 및 Blue unchanged
![실제 Green ON 8/8 HIT 및 Blue unchanged](../evidence/2026-11-30/redis/1130-06-redis-hit-masked.png)

### 100/100 HIT 평균15.61ms P95 51.46ms
![100/100 HIT 평균15.61ms P95 51.46ms](../evidence/2026-11-30/redis/1130-07-benchmark-masked.png)

### 격리 FALLBACK 4/4, 별도 정상 HIT 4/4, 임시 Pod 삭제 및 기존 배포 유지
![격리 FALLBACK 4/4, 별도 정상 HIT 4/4, 임시 Pod 삭제 및 기존 배포 유지](../evidence/2026-11-30/redis/1130-08-fallback-recovery-masked.png)

### ALB 기존 Target draining 2개, 신규 healthy 2개
![ALB 기존 Target draining 2개, 신규 healthy 2개](../evidence/2026-11-30/redis/1130-09-target-draining-masked.png)
