# DAY5 최종 · 고부하 장애 대응 및 성능 검증 (2026-12-02 KST)

담당: 강찬영(CI/CD·부하시험·분석·배포·재검증), 이준호(앱 수정 PR #63), 이우빈(AWS 지표·DB 연결 한도·CPU 통계). 이 문서는 실제 콘솔/스크린샷 전사, 팀원 보고, 코드 근거를 구분한다. 오전의 [배포/롤백 기록](1202-final-release.md)과 [초기 부하 시험](1202-k6-loadtest.md)을 대체하지 않고 오후 결과를 이어 기록한다.

## 결론 및 발표 KPI

**동일 1,000 VU 장애 조건에서 HTTP 503 4,618→0, 실패율 68.66%→0.0109%, P95 1,550→200.73ms(87.05% 감소), 12초 중단→60초 완료.** 기존 t3.medium 워커 2대, 활성 Pod 2개, Pod당 CPU 500m 유지. 1,500 VU 60초 PASS(83,183 요청, 83,125 HTTP200, 1,363.49 RPS); 2,000 VU 실패율 초과로 약 12초 자동 중단, 636건 HTTP 응답 미수신. 최대 수용량이나 전체 기능·장시간 SLA가 아니라 캐시 활성화된 공지 목록 GET의 단기 관측이다.

![최종 성능 비교 — 실측값 재구성](../evidence/1202-performance-final.svg)

## 시험 방법
- 동일 Windows k6 클라이언트, HTTPS GET /notices, constant VUs, 요청 후 sleep 1s, timeout 5s, redirects=0. 목표 60초, graceful stop 30초(실제 정상 실행 약 61초). checks >99%, http_req_failed <1%, P95 <1000ms, 실패율/지연 자동 중단 활성화(10초 후 평가). 승인된 환경에서만 수행; 추가 부하 시험 종료.
- 최초 10/30/100/300 VU는 PR62의 당시 기록. 이후 1,000 VU 장애 및 개선 후 반복 시험을 포함하여 [전체 CSV](1202-performance-observed.csv)로 구분. 빈 값은 미확인, HTTP status 0은 HTTP 응답 미수신이지 서버 상태코드가 아님. 콘솔 표시 절삭과 실제 정수 건수로 계산한 비율의 차이를 허용한다.
- k6 RPS는 실패 포함 전체 요청 처리량이며 12초 중단 시험과 60초 완료 시험은 기간이 다르다. VU는 실제 사용자 수가 아니다. Cache HIT 비율은 모든 요청을 분모로 하므로 실패가 많으면 낮아진다. k6 JSON 원시 데이터는 사용자 PC에 있으며 이 문서의 CSV는 화면 전사 요약이다.

## 1. 최초 장애 발견 및 교차 검증
- 12:01 KST 전후 1,000 VU 12초 자동 중단. 총 6,727, HTTP200 2,108, HTTP503 4,618, status0 1. 평균 609.51ms, P95 1.55s, P99 2.32s, RPS 561.49, HIT 879/6727.
- CloudWatch 03:01 UTC 1분 집계 툴팁: RequestCount 7,208, Target5XX 4,618, Target2XX 2,115, ELB4XX 475, TargetResponseTime P95 1.3221806224s. k6 503과 Target5XX 건수가 일치하지만 집계 대상과 시간은 다름.
- Green 2개 Pod 로그에서 exception/error/timeout/connection/severe/pool 키워드 미검출. 앱은 DB 예외 시 로깅 없이 503 반환(운영 소스 notice.jsp, index.jsp, view.jsp). 부하 제거 후 health/db/storage UP, Pod 재시작 0, HTTP200 MISS1/HIT5 확인.
- AWS 담당 11:30~12:05 KST 보고: Worker 최대 CPU 12.27%,13.46%, 크레딧 고갈 없음(5분), RDS CPU 최대 6.49%/12:01 5.99%, DB Connections 37, FreeableMemory 최소 132.91 MiB, Read/Write Latency 최대 2.00/2.15ms. Redis CPU 최대3.77%, Engine CPU 최대2.10%/12:01 0.52%, 연결13, 메모리1.60%, eviction0.
- AWS 담당이 실제 MariaDB max_connections=30 및 MariaDB 내부 상태/Tomcat 로그에서 연결 한도 초과를 확인했다고 보고. 원본 오류 로그는 이 문서에 없음. CloudWatch DBConnections 37과 max_connections 30의 계측 의미 차이는 있을 수 있으므로 그래프만으로 직접 확정하지 않는다.
- 코드 조사: Redis 풀 8, 대기 100ms, 연결/소켓 timeout 200ms, 포화 예외도 장애로 처리하여 10초 Fallback; DriverManager 요청별 신규 연결. Redis 순간 포화 → 일괄 DB 우회 → DB 연결 폭주 가능성이 주요 가설. 포화 자체는 미측정이므로 모든 인과 고리를 확정하지 않는다.

## 2. 개선 및 팀 협업
- [PR #63](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/63), 서버 담당 구현: Redis maxTotal 8→32, wait 100→200ms, 풀 포화는 해당 요청만 DB 우회, 실제 장애만 10초 우회; HikariCP 도입, DB wait 2s, DB 오류 요약 마스킹 로그(예외 종류, SQLState, 코드, 민감값 제거 메시지), 화면 오류 마스킹. 초기 pool 15→10→4로 조정.
- RDS max_connections 30, Blue/Green 각2, maxSurge1씩, 계획상 최대6 Pod. 모두 개선 버전일 때 6×4=24, 6개 여유(기타 접속은 별도). 기존 Green은 DriverManager 방식이므로 env=4만으로 제한되지 않는다. /health 포함 8개 DB 경로 getConn/반납은 PR 담당 보고 및 코드 근거. readiness /health 3s, liveness TCP.
- PR CI 3/3 통과, 7b628a5 최신 검토 후 squash merge 6622fd0bb043893b5c9a9ef081323b8b64b5ad25. 이후 README 자동 갱신 commit 72c29ee는 앱 변경 없음.
- Jenkins CI #50 14:05:29~57: Java17 Maven 25 tests/0 fail/0 error, WAR, Docker H2 health, OCI revision, ECR digest 검증. 수동 handoff skip. [정제 발췌](1202-ci50-excerpt.log). CD는 DEPLOY_SWITCH 수동 수행 후 실제 public /health blue 72c29ee, DB/storage UP, Blue/Green 4 Ready/0 restart. 정확한 CD 콘솔 전체와 전환 시간은 미확보; 오전 23.55s 전환과 혼동 금지.
- DB_POOL_MAX=4 명시: 대기 Blue 먼저 적용, 신규 이미지 Blue 배포 및 운영 전환 후 대기 Green env 변경. 기존 release script는 후보 template 복사 후 image/GIT_COMMIT 갱신하므로 기존 env를 유지한다. 재생성 renderer/설정 전체의 영속화 및 자동 검증은 미구현.
- 전환 후 HTTP200 10/10인데 X-Smoke-Cache DISABLED 10/10. Blue REDIS_ENABLED/HOST/PORT/PASSWORD 모두 누락, Green만 설정. Secret 값 조회 없이 Green의 4개 환경 변수 및 secretKeyRef 복사, resourceVersion test + server dry-run, 배포 lock, Blue rollout 성공. 이후 MISS1/HIT9, HTTP200 10/10. 실제 Secret 값 및 주소 미기록.
- 최종 Blue 활성 commit 72c29ee, 기존 Green 9409522 대기. Blue/Green CPU requests 250m/limits500m, memory512Mi/1Gi, env DB_POOL_MAX=4. 2 워커 분산, 재시작0.

## 3. 300 VU 재시험 및 CPU 비교
| 시험 | 총 요청 | 실패 | P95 ms | RPS | 판정 |
|---|---:|---:|---:|---:|---|
| 초기 버전 | 17628 | 22 | 89.94 | 289.04 | PASS |
| 신규 Blue 첫 시험 | 2950 | 0 | 1748.35 | 244.53 | FAIL 12.1s |
| 500m 반복1 | 17782 | 5(status0) | 65.66 | 291.49 | PASS |
| 500m 반복2 | 17929 | 6(status0) | 25.61 | 293.93 | PASS |
| A 500m | 17908 | 0 | 20.34 | 293.55 | PASS |
| B 1000m | 17707 | 0 | 25.35 | 290.39 | PASS |
| 500m 복원 직후 | 3095 | 4(status0) | 약1410 | 258.07 | FAIL 12s |
- 신규 Blue 첫 시험 HIT2944/2950=99.80%, 503 0, DB 오류 각각0, waiting 평균243.09ms/P95 1734.91ms, 전체 평균244.18ms/P95 1748.35ms. receiving 평균1.08ms/P95 0.55ms; TCP/TLS P95 45.74/115.97ms. 지연은 첫 응답 대기 중심(단, ALB/네트워크/서버 내부 구분 불가).
- Pod limit 500m, active 합1 vCPU. Ansible RBAC pods/exec와 HPA list Forbidden은 정상 제한, 추가 권한 부여하지 않음. AWS 관리자 cpu.max 50000 100000, 15:01:46 누적 Pod1 periods1875/throttled354(18.87%)/20.069706s, Pod2 2097/356(16.98%)/25.527129s. 시험만의 값 아님.
- A 종료 확인 15:29:19, 역산 시작 약15:28:18. AWS 측 15:26:23~15:29:52(209s, 정확한 60s 아님) delta Pod1 888/16=1.80%, 0.479s; Pod2 980/28=2.86%, 0.813s; 동일 UID/container, restart0. B 종료15:36:56, 기준값 측정15:38:07로 시험구간 delta 미확보.
- B는 Blue CPU limit만 1000m 변경, request250m, RAM, DB4/Redis32, 이미지, replicas 유지. 롤아웃 후 60회 가벼운 워밍업. A/B 모두 PASS, 1000m에서 유의한 개선 관측 안 됨; 워밍업/실행 순서 및 반복 측정 제한 때문에 500m가 본질적으로 더 빠르다고 단정하지 않는다. 500m로 복원.
- 복원 직후 다시 P95 약1.41s로 중단. Redis HIT3086/3095=99.71%, HTTP200 3091/status0 4, waiting P95 1417.80ms. 신규 Pod 초기 성능 문제 가능성(JVM/JIT, 스레드, Redis 풀, throttling)이며 미확정. 이후 같은 설정의 정상 시험은 이미 충분히 수행됨. 추가 재시작/설정 변경 없이 최종 시험 진행.

## 4. 최종 동일 조건 재시험 및 탐색
| 항목 | 개선 전 1,000 | 개선 후 1,000 | 1,500 탐색 | 2,000 탐색 |
|---|---:|---:|---:|---:|
| 총 요청 | 6727 | 55095 | 83183 | 17896 |
| HTTP200 | 2108 | 55089 | 83125 | 17260 |
| 실패 | 4619 | 6 | 58 | 636 |
| HTTP503 | 4618 | 0 | 미분류 | 0 |
| HTTP502 | 0 | 1 | 미분류 | 0 |
| status0 | 1 | 5 | 미분류 | 636 |
| 실패율 | 68.66% | 0.0109% | 0.0697% | 3.5539% |
| 평균 ms | 609.51 | 78.40 | 61.57 | 61.56 |
| P95 ms | 1550 | 200.73 | 198.08 | 287.18 |
| P99 ms | 2320 | 496.25 | 495.10 | 904.36 |
| RPS | 561.49 | 902.11 | 1363.49 | 1492.88 |
| Cache HIT/전체 | 879/6727 | 55085/55095 | 83108/83183 | 17251/17896 |
| 결과 | 12초 FAIL | 60초 PASS | 60초 PASS | 12초 FAIL |
| 종료 확인 KST | 약12:01 | 15:55:47 | 16:00:27 | 16:01:58 |
- 1,000 VU 후 Blue 두 Pod 각각 DB 오류 로그 0(06:54 UTC 이후), Pod4 Running restart0, health/db/storage UP. 1,500 VU 실패 58건 상세 코드 및 별도 DB 로그 미확보; timeout 경고 관측. 2,000 VU 636건 모두 status0, 503 없음; 체크/실패율 임계치 자동 중단. 종료 후 Pod4 Running restart0, Blue 72c29ee health/db/storage UP. 2,000 VU의 DB 오류 로그 별도 미확보. 원인 클라이언트/네트워크/ALB/서버 구분 미확정.
- 1,500 VU는 시험한 조건 중 최고 통과 규모, 2,000 VU는 한 번 실패. 1,500~2,000 사이 정확한 한계 및 지속 용량은 미확정. 1,000 VU 대비 1,500 VU의 전체 RPS 증가 약51.14%, 실패율도 상승. 2,000 VU는 60초 완료 비교가 아님. 추가 시험 종료.

## 5. 최종 CloudWatch 증빙 (사용자 캡처)
시간 설정 12/2 15:54:00~16:05:59 KST, 서울. 화면에 보이는 점 및 축으로 읽은 근사값, 툴팁/원시 CSV 아님.
- ALB 1분 Sum RequestCount/Target5XX/ELB5XX, TargetResponseTime p95 오른쪽 축: 시험구간 요청 피크 약45k/분, p95 축 상단 약693ms, 초기 15:58경 지연 피크. 15:55경 ELB5XX 점 존재. 소량 오류는 축에 묻히므로 정확한 5XX 건수는 단정하지 않음. k6의 HTTP 상태 분류와 함께 사용.
- RDS 1분 Maximum DatabaseConnections/CPU, Minimum FreeableMemory(오른쪽): 연결 약4~6, CPU 약2.94~6.67%, 메모리 약143.5~150M bytes. 30 한도 대비 관측 여유. 순간 피크/내부 DB 상태는 별도.
- Redis 1분 Maximum EngineCPU/CurrConnections 오른쪽, Sum CacheHits/Misses 왼쪽: 연결 약55~69, HIT 피크 약53.3k/분, Engine CPU 상대적으로 낮게 보임. 정확한 CPU·MISS 값 미확인. 그래프 x축이 일부 15:50부터 표시되므로 시간 설정과 표시 범위 구분.
- EC2 두 worker 5분 Maximum CPU, Minimum CPUCreditBalance, Maximum CPUSurplusCreditBalance: CPU 최대 약28.4%, 크레딧 잔량 유지, surplus 0으로 보임. 5분 단위로 순간 Pod throttling을 배제하지 않음. 15:50~16:00 표시 샘플 기준, 시험 종료까지 모든 점 수신을 보장하지 않음.
- AWS 비용 관리 별도 담당자 보고: SSM SecureString→Lambda 전용 IAM→Cost Explorer→Slack 수동 성공, EventBridge rate(4h) 활성, Budgets 크레딧 제외/SNS 기존 3 조건 유지, 실제 스케줄 실행 미확인, Business Support+ 해지/크레딧 복구 답변 대기. 이번 부하의 실제 청구액 미확인, 고정 인프라 증설 없음.

## 6. 재발 방지 및 남은 과제 (제안, 미구현)
1. 후보 배포 전 REDIS_* Secret 참조/DB_POOL_MAX/CPU 등 allowlist 설정 일치 검사, 누락 시 전환 차단. 실 운영 값을 저장소에 하드코딩하지 않는다.
2. 정상 readiness와 부하 준비 상태를 구분; 후보 워밍업·단계적 전환·측정 지표 보강. 신규 Pod 지연 재현은 향후 과제, 현재 추가 부하 금지.
3. HikariCP active/pending/timeout, Redis pool exhaustion, Tomcat thread, GC, container throttling delta 수집; 기존 RBAC 유지. 필요 시 별도 승인.
4. 2,000 VU status0 원인 분리 및 장시간/혼합 부하 시험은 범위 외. 원시 JSON과 CD 로그, MariaDB 오류 원문, 1,500 상세 상태코드, 정확한 CloudWatch 툴팁 값은 미수집. 실제 마스킹 캡처는 [32장 색인](../evidence/1202-afternoon-screenshot-index.md) 참조; 원본 성공 화면을 합성하지 않는다.

## 발표용 근거
[발표 제작 가이드](../../docs/presentation/cicd-day5-storyboard.md) · [CSV](1202-performance-observed.csv) · [CI #50 발췌](1202-ci50-excerpt.log) · [오전 HTTPS/롤백 698건](1202-final-release.md) · [11/30 자동 연쇄](1130-full-cicd-auto-release.md) · [PR63](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/63).

## 실제 증빙 화면

![개선 전 1,000 VU](../evidence/2026-12-02-performance/27-before-1000-abort-masked.webp)

![개선 후 1,000 VU](../evidence/2026-12-02-performance/12-final-1000-summary-masked.webp)

[CloudWatch ALB](../evidence/2026-12-02-performance/01-cloudwatch-alb-masked.webp) · [RDS](../evidence/2026-12-02-performance/02-cloudwatch-rds-masked.webp) · [Redis](../evidence/2026-12-02-performance/03-cloudwatch-redis-masked.webp) · [EC2](../evidence/2026-12-02-performance/04-cloudwatch-workers-masked.webp) · [전체 32장](../evidence/1202-afternoon-screenshot-index.md).
