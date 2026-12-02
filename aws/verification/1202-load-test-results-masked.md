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
