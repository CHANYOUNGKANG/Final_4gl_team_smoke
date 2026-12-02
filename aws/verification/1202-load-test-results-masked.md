# DAY5 후속 근거 통합 안내

이 파일은 이우빈의 기존 [PR #64](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/64)에 있던 `aws/verification/1202-load-test-results-masked.md`를 현재 담당 브랜치에 통합한 기록이다. **원문 본문을 그대로 보존하고 후속 수집 결과를 아래에 추가했다.** 원본 기준은 커밋 [`20062924d0be1f4681df582c92bf7bc3bae28d18`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/blob/20062924d0be1f4681df582c92bf7bc3bae28d18/aws/verification/1202-load-test-results-masked.md)이다. 별도 PR #64 또는 그 브랜치를 수정·종료·병합했다는 뜻이 아니다.

원문에 있는 “2000 VU 실패율 미확정”, “CloudWatch 캡처·SQL 미확보”는 **당시 부분 수집 상태**다. 후속 자료에서는 실패율, 실제 CloudWatch 캡처, SQL 한도·누적 통계가 확인되어 이 파일 끝에서 보완한다. 사용자 메시지의 DB 오류 발췌는 추가 검색으로 회수했으며, 앱 오류 로그 파일 전문·시험별 카운터 차분과 CPU 파일 자체는 미확보다.

---

<!-- BEGIN PRESERVED PR64 BODY -->
# 2026-12-02 AWS 부하 시험 증빙 (부분 확보)

## 최종 시험 결과 (CI/CD 담당자 전달값)
시간대 KST (UTC+09:00). 종료 확인 시각이며 시작 시각 및 개별 상세 k6 원본은 미첨부.
| VU | 종료 | 결과 |
|---:|---|---|
| 1000 | 15:55:47 | PASS |
| 1500 | 16:00:27 | PASS |
| 2000 | 16:01:58 | 실패율 임계치 초과로 자동 중단 |

1500 VU는 해당 시험 시나리오에서 관측된 통과 부하이며 운영 환경의 최대 수용량을 보증하지 않는다. 2000 VU의 정확한 실패율 및 병목 원인은 미확정.

## cgroup v2 CPU 측정 원본 수치 (식별자 제거)
측정 범위 15:59:52–16:05:25 KST (333초), Blue 컨테이너 2개. 두 시점 각각 동일 UID/ContainerID, restart=0, cpu.max=50000 100000. Pod 식별자는 A/B로 대체.
| Pod | 시점 | usage_usec | user_usec | system_usec | nr_periods | nr_throttled | throttled_usec |
|---|---|---:|---:|---:|---:|---:|---:|
| A | before | 60419152 | 52237393 | 8181759 | 2946 | 1079 | 94021462 |
| A | after | 77603877 | 64996123 | 12607753 | 4260 | 1214 | 103716078 |
| B | before | 66516482 | 56930276 | 9586206 | 3230 | 1241 | 142202140 |
| B | after | 82368395 | 68373347 | 13995047 | 4638 | 1309 | 145707305 |

| Pod | delta periods | delta throttled | ratio | delta usage (s) | delta throttled (s) |
|---|---:|---:|---:|---:|---:|
| A | 1314 | 135 | 10.27% | 17.184725 | 9.694616 |
| B | 1408 | 68 | 4.83% | 15.851913 | 3.505165 |
| Combined | 2722 | 203 | 7.46% | 33.036638 | 13.199781 |

Ratio = delta nr_throttled / delta nr_periods * 100. Throttled time is cumulative cgroup accounting, not HTTP response delay or outage time.
The measurement window excludes the 1000 VU test, includes the final part of the 1500 VU test and the reported 2000 VU test window to the extent covered, plus non-test time. It cannot isolate per-test CPU statistics. Source: AWS operator terminal transcript (cpu-last-before.txt / cpu-last-after.txt), supplied in project conversation.

## Earlier database incident (prior investigation summary, NOT a raw log)
Earlier 1000 VU failure was investigated separately; the reported application error was `Too many connections`. The earlier project investigation reported MariaDB max_connections=30 and subsequent application DB pool adjustment to 4. Original log and SQL output must be attached separately after masking. No attribution of the final 2000 VU failure to MariaDB is established.

## Missing evidence / follow-up capture (read-only)
CloudWatch time range 2026-12-02 15:54–16:03 KST = 06:54–07:03 UTC. No raw measurements or screenshots for that time range were available when this document was committed.
- ALB: RequestCount Sum, HTTPCode_Target_5XX_Count Sum, HTTPCode_ELB_5XX_Count Sum, TargetResponseTime p95, HealthyHostCount Minimum.
- RDS: DatabaseConnections Maximum, CPUUtilization Average/Maximum, FreeableMemory Minimum.
- Redis: EngineCPUUtilization, CurrConnections, CPUUtilization, Evictions (Sum), cache hit/miss if available.
- Worker EC2: CPUUtilization, CPUCreditBalance; preserve native 5-minute granularity where applicable.
- Original earlier MariaDB connection-limit log or application log and SQL output; preserve timestamp, exact error, numeric counters and distinguish historical incident from final test.
- Redact credentials, tokens, webhook URLs, AWS account/ARN/resource IDs, hostnames, IP addresses, endpoint URLs, and unrelated request/user data before public upload. Use opaque masking or export only allowlisted fields. Do not add raw sensitive logs to Git history.

No new load test, infrastructure change, or application deployment is requested. CloudWatch graphs and original historical database log remain outstanding; this document is not evidence that they were collected.

<!-- END PRESERVED PR64 BODY -->

---

## 2026-12-02 후속 수집으로 확인한 내용

### 1. 최종 부하 결과와 오류 분류

최신 main의 [CI/CD 오후 검증](../../cicd/verification/1202-performance-final.md), [실측 전사 CSV](../../cicd/verification/1202-performance-observed.csv) 및 연결된 팀원 화면을 기준으로 추가했다. 이는 CI/CD 담당의 k6 실행·기록이며 AWS 담당의 독자 실행으로 표현하지 않는다.

| VU | 종료 KST | 요청 | 실패 | 실패율 | P95 | 판정 |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 1,000 | 15:55:47 | 55,095 | 6 | 0.0109% | 200.73ms | 60초 PASS |
| 1,500 | 16:00:27 | 83,183 | 58 | 0.0697% | 198.08ms | 60초 PASS |
| 2,000 | 16:01:58 | 17,896 | 636 | **3.5539%** | 287.18ms | 약12초, 실패율 임계 초과 자동 중단 |

2,000 VU의 실패636건은 팀 전사 기준 모두 `status=0`(HTTP 응답 미수신), HTTP503/502는 각각0이다. 최종 시험을 초기 MariaDB 연결 한도 장애와 동일 원인이라고 판단할 근거는 없다. 1,500 VU는 이 시나리오에서 통과한 시험 규모이며 서비스 최대 수용량을 뜻하지 않는다.

### 2. CloudWatch 실제 화면이 후속 확보됨

main에 이미 게시된 아래 원본 캡처를 재사용하며 같은 파일을 중복 저장하지 않는다.

- [ALB](../../cicd/evidence/2026-12-02-performance/01-cloudwatch-alb-masked.webp): 요청·응답 시간·5XX·HealthyHostCount.
- [RDS](../../cicd/evidence/2026-12-02-performance/02-cloudwatch-rds-masked.webp): CPU·DB 연결·FreeableMemory.
- [Redis](../../cicd/evidence/2026-12-02-performance/03-cloudwatch-redis-masked.webp): CPU·Engine CPU·CurrConnections·메모리.
- [워커 EC2](../../cicd/evidence/2026-12-02-performance/04-cloudwatch-workers-masked.webp): CPU·CPU 크레딧. 5분 지표를 1분 실측으로 바꾸지 않음.

추가로 프로젝트 실제 대시보드 원본에서 06:54~07:03 UTC 범위, Blue/Green Healthy2, ASG Desired/InService2를 확인했다. **06:55 UTC(15:55 KST)에 ELB5XX=1 표시점이 있으므로 전체 오류0으로 요약하지 않는다.** Redis CurrConnections는 1분 Maximum 그래프에서 최대69다. 화면의 근사값과 정확한 CLI 표의 값을 구분한다. 위 네 장이 본 저장소의 재사용 근거이며, 추가 대시보드 원본 전체를 이번 AWS 파트에 중복 업로드하지 않았다.

### 3. 오전 SQL 결과가 실제 이미지로 확보됨

[MariaDB 한도·누적 통계](../evidence/1202-rds-sql-limits-counters-masked.png), [UTC 시각 포함 후속 조회](../evidence/1202-rds-sql-measured-at-masked.png), [화면 선택 전사](1202-rds-sql-observed.log)를 추가했다. `max_connections=30`, `Connection_errors_max_connections=2500`, `Aborted_connects=4732`, `Max_used_connections=33`을 실제 화면으로 확인했다. 두 번째 조회의 `UTC_TIMESTAMP()`는 **03:47:56 UTC = 12:47:56 KST**이며 `Connections=412811`, `Threads_connected=3`이다.

이 값은 누적 통계다. 해당 시험 전후 차분이나 `Too many connections` 앱 오류 문구를 대신하지 않는다. 추가 검색에서 사용자 메시지의 오류 발췌는 회수했다. **앱 오류 로그 파일 전문·시험별 카운터 차분은 미확보이고, 최종 2,000 VU 실패 원인은 여전히 미확정**이다. [시간·지표별 상세 분석](../operations/1202-performance-and-cpu.md)에서 오전 CLI 원문461행과 오후 지표를 분리했다.

### 4. CPU 원본의 확보 수준

보존한 CPU before/after 수치는 Personal Context로 회수한 사용자의 **16:05:52 KST 메시지**에 포함된 터미널 출력과 기존 PR #64에서 교차 확인한 것이다. `cpu-last-before.txt`·`cpu-last-after.txt` 자체나 같은 화면의 원본 첨부를 확보했다고 주장하지 않는다. 원본의 333초 구간·동일 컨테이너·재시작0·500m 제한과 계산은 유지하며, 별도 1,000/1,500/2,000 VU 구간별 수치로 나누지 않는다.
