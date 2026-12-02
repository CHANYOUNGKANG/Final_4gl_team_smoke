# 2026-12-02 DAY5 — AWS 지표·DB 연결 한도·컨테이너 CPU 분석

담당: **이우빈 · AWS**. 목적은 CI/CD 담당의 부하 시험과 같은 시간대의 AWS 지표를 대조하고, 인스턴스 CPU·DB 연결·Redis 상태·컨테이너 CPU 제한을 구분해 판단하는 것이다. 이번 게시 과정에서 부하 시험이나 인프라 변경을 새로 실행하지 않았다. [공통 요구사항](../../docs/requirements/README.md) · [공통 아키텍처](../../docs/architecture/README.md) · [IP 설계](../../docs/architecture/ip-plan.md).

## 1. 실제 원문과 실행 위치

| 자료 | 실제 확보 범위 |
| --- | --- |
| 사용자 첨부 `붙여넣은 텍스트(1)(20261202-032746).txt` | 12:27:45 KST 업로드, 1,034줄. CloudShell형 `~ $` 프롬프트의 `aws` CLI 명령·출력 원문 |
| [CloudWatch 공개용 원문](../verification/1202-cloudwatch-cli-observed.log) | 실제 명령·표 순서 보존, 관리 리소스 식별자만 치환. 첫 비용/예산 출력 조각은 불완전 상태로 표시 |
| [지표 표 추출 CSV](../verification/1202-cloudwatch-observed.csv) | 원문 표에서 직접 추출한 **461개 데이터 행**. 숫자의 문자열과 UTC 시각 보존, 원문 줄 번호 연결 |
| [SQL 화면 전사](../verification/1202-rds-sql-observed.log) | 당일 실제 캡처 2장에 보이는 SQL·출력만 전사. MariaDB 버전·연결 한도·누적 통계와 UTC 측정 시각 |
| [CPU 최종 측정](../verification/1202-load-test-results-masked.md) | 기존 PR #64의 실제 측정 수치와 후속 대조. UID/컨테이너 연속성·재시작·측정 기간을 구분 |
| [CI/CD 오후 검증](../../cicd/verification/1202-performance-final.md) | 팀원의 k6·앱 수정·배포·최종 재시험 근거. AWS 담당 개인의 앱 구현 실적으로 복제하지 않음 |

명령 출력으로 확인한 리전은 `ap-northeast-2`, 지표 조회 구간은 **11:30~12:05 KST = 02:30~03:05 UTC**다. AWS CLI 버전과 CloudShell 로그인 주체 ARN은 이 첨부에서 확보하지 않았으므로 추정하지 않는다. 실제 권한을 새로 부여하거나 지표를 재조회한 것으로 쓰지 않는다.

## 2. 실제 수집 순서·명령

원문은 `AWS_PAGER` 해제 → 리전/START/END 설정 → `cw()` 조회 함수 → 실행 중 EKS 워커 인스턴스 검색 → EC2 상세 모니터링 상태 확인 → 워커 지표 → RDS → Redis → ALB 순서다. 구간·통계·단위를 고정해 출력하고 `sort_by(Datapoints,&Timestamp)`로 시간순 정렬했다.

```bash
export AWS_PAGER=""
REGION=ap-northeast-2
START="2026-12-02T02:30:00Z"
END="2026-12-02T03:05:00Z"

cw() {
  local NS="$1"
  local METRIC="$2"
  local PERIOD="$3"
  local STATS="$4"
  shift 4

  echo
  echo "===== $NS / $METRIC ====="
  echo "Dimensions: $*"
  echo "Period: ${PERIOD}s"

  aws cloudwatch get-metric-statistics \
    --region "$REGION" \
    --namespace "$NS" \
    --metric-name "$METRIC" \
    --dimensions "$@" \
    --start-time "$START" \
    --end-time "$END" \
    --period "$PERIOD" \
    --statistics $STATS \
    --query 'sort_by(Datapoints,&Timestamp)' \
    --output table
}
```

이 함수는 **실제 첨부의 함수 정의를 옮긴 것**이다. 원문에 있는 개별 호출·출력은 [전체 로그](../verification/1202-cloudwatch-cli-observed.log)에 보존했다. 두 워커의 `Monitoring: disabled`를 확인해 EC2 CPU와 크레딧은 300초, RDS·Redis·ALB는 60초로 조회했다. ALB 응답 시간은 별도 `--extended-statistics p95` 호출을 사용했다. 5분 CPU 값을 1분 해상도로 재구성하지 않는다.

## 3. 오전 장애 구간의 실제 AWS 관찰

아래 최대·최소는 **이번 원문에 반환된 구간 내 표본**을 직접 집계한 값이다. 순간 전체 피크, 과거 전체 기간 또는 최종 오후 시험의 값으로 확대하지 않는다.

| 대상·지표 | 원문 관찰값 | 해석 범위 |
| --- | --- | --- |
| 워커1/2 CPU 최대 | **12.2738% / 13.4583%** | 각 7개, 5분 통계. 컨테이너의 순간 throttling 부재를 증명하지 않음 |
| CPUCreditBalance 최소 | **434.9855801 / 576** | 반환 표본에서 잔량 유지 |
| CPUSurplusCreditBalance 최대 | **양쪽 0** | 해당 표본의 관찰값. 실제 추가 청구액 검증과 다름 |
| RDS CPU 최대 | **6.4900%**, 12:01 표본 **5.9917%** | 각 1분 표본 |
| RDS DatabaseConnections 최대 | **37**, 12:01 표본 | DB 내부 `max_connections`나 실제 오류 문구를 이 지표 하나로 확정하지 않음 |
| RDS FreeableMemory 최소 | **139,366,400 bytes ≈ 132.91 MiB** | 반환 Minimum 표본 |
| RDS Read/Write latency 최대 | **2.000 / 2.145 ms** | 원문 Seconds를 ms로 환산 |
| Redis CPU / Engine CPU 최대 | **3.7703% / 2.0997%** | 12:01 Engine CPU **0.5168%** |
| Redis 연결·메모리·퇴거 | 연결 **13**, 메모리 최대 **1.5967%**, 반환된 eviction 합 **0** | Redis 클라이언트 풀의 순간 포화와 다른 계측 |
| ALB 12:01 요청 | **7,208** | 1분 RequestCount Sum |
| ALB 12:01 Target 5XX | **4,618** | 팀 k6의 HTTP503 4,618건과 건수 일치. 시간·대상 정의는 별도 |
| ALB 12:01 ELB 4XX | **475** | ELB 오류와 Target 오류 구분 |
| ALB 12:01 TargetResponseTime p95 | **1.3221806223583479초** | 서버 측 CloudWatch 백분위. k6 전체 요청 P95와 같은 측정이 아님 |

원문에는 **11:33 KST의 ELB 5XX 3건**도 있다. “조회 구간 ALB 오류 0”으로 요약하지 않는다. `TargetConnectionErrorCount`는 데이터 표가 반환되지 않았고 p95는 일부 시점만 반환됐다. 빈 구간을 0 또는 성공으로 채우지 않는다. 이 CSV는 화면 추정치가 아니라 실제 CLI 표의 숫자를 옮긴 자료이며, API JSON 전체나 모든 지표의 원시 이벤트를 확보했다는 의미는 아니다.

## 4. DB 연결 한도 조사와 팀 개선

초기 1,000 VU 시험의 `Too many connections`는 프로젝트 사용자·팀원 조사 보고다. 추가 Personal Context 검색에서 12:35:22 KST 사용자 메시지의 03:01:15~03:01:24 UTC 오류 발췌가 회수됐다. **앱 오류 로그 파일 전문과 시험 전후 카운터 차분은 미확보**이며, 검색된 발췌를 직접 내려받은 로그 파일로 표시하지 않는다. 별도로 원본 이미지 2장을 확보해 **MariaDB 10.11.19의 실제 SQL 결과**를 확인했다. 첫 화면은 12:46:15 KST 업로드이며 정확한 실행 시각은 표시되지 않는다. 두 번째 화면은 `UTC_TIMESTAMP()`로 **03:47:56 UTC = 12:47:56 KST**를 직접 표시한다. [SQL 화면 1](../evidence/1202-rds-sql-limits-counters-masked.png) · [시각 포함 화면 2](../evidence/1202-rds-sql-measured-at-masked.png) · [선택 전사](../verification/1202-rds-sql-observed.log).

| SQL 항목 | 실제 반환값 | 해석 범위 |
| --- | ---: | --- |
| `max_connections` / `max_user_connections` | **30 / 0** | 조회 시점 전역 설정 |
| `connect_timeout` / `wait_timeout` | **10 / 28,800초** | 조회 시점 설정. 현재 연결 수와 다름 |
| `Connection_errors_max_connections` | **2,500** | 누적 오류 수. 해당 1,000 VU 시험에서 늘어난 수는 미확정 |
| `Aborted_connects` | **4,732** | 누적 연결 실패 통계 |
| `Max_used_connections` | **33** | 누적 최대. 현재 한도 30과의 차이 원인은 이 화면으로 확정 불가 |
| `Threads_connected` / `Threads_running` | **3 / 1** | 첫 조회의 현재 연결·실행 스레드 |
| `Connections` | **412,811** | 12:47:56 측정 화면의 누적 연결 수 |
| `Uptime` | **420,390초** | 첫 조회의 서버 누적 가동 시간 |

두 이미지의 오류 누적값은 같고, 조회 기간을 시험 전후로 맞춘 차분이 아니다. 따라서 2,500건 전부를 오전 시험이나 오후 2,000 VU에 귀속하지 않는다. `Max_used_connections_time`은 첫 SQL에서 요청했지만 반환 행에 없으므로 시각을 만들어 채우지 않는다. CloudWatch `DatabaseConnections=37`과 SQL `Max_used_connections=33`은 서로 다른 지표·시각의 수치로 유지한다.

팀원 자료에서 확인한 개선은 서버 담당 PR #63의 Redis 풀·HikariCP 변경과 CI/CD 담당의 배포·재시험이다. DB_POOL_MAX를 Pod당4로 맞췄고, 개선 버전 6 Pod를 가정하면 24연결이라는 용량 계산을 사용했다. 기존 버전이 DriverManager를 사용하므로 환경 변수만4라고 해당 프로세스가 제한된 것으로 보지 않는다. 상세 구현·실제 배포·Redis 설정 누락 복구는 [팀 오후 기록](../../cicd/verification/1202-performance-final.md)을 그대로 연결한다.

AWS 담당의 실적은 AWS 지표·DB 한도 확인을 통한 원인 조사 협업과 CPU 계측이다. 앱 코드 전체 개선이나 k6 시험 전체를 개인 구현 실적으로 적지 않는다. Redis 풀 포화 → DB 연결 폭주라는 인과관계 중 직접 계측하지 않은 부분은 가설로 남긴다.

## 5. CPU 제한 비교와 최종 333초 측정

초기 누적 cgroup 통계와 시험 구간의 차분은 서로 다르다. 팀 기록의 15:01 누적 throttling 비율을 특정 60초 시험의 비율로 사용하지 않는다. 300 VU A/B는 CPU limit500m와1000m 모두 PASS였으며, 1000m의 유의한 개선은 관측하지 못했다. 실행 순서·워밍업·측정 범위가 달라 500m가 본질적으로 더 빠르다고 단정하지 않는다. 이후 limit500m로 복원했다. [A/B 실제 결과와 한계](../../cicd/verification/1202-performance-final.md).

최종 별도 측정은 **15:59:52→16:05:25 KST, 333초**다. Personal Context로 회수한 사용자 제공 터미널 출력과 PR #64에 보존된 수치에서 두 시점의 동일 UID·ContainerID, restart0, `cpu.max=50000 100000`을 확인했다. `cpu-last-before.txt`·`cpu-last-after.txt` 파일 자체 또는 해당 화면 캡처를 다운로드한 것은 아니다. 원시 식별자는 공개하지 않는다.

| Pod | Δnr_periods | Δnr_throttled | 비율 | Δusage_seconds | Δthrottled_seconds |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 1,314 | 135 | **10.27%** | 17.184725 | 9.694616 |
| B | 1,408 | 68 | **4.83%** | 15.851913 | 3.505165 |
| 합계 | 2,722 | 203 | **7.46%** | 33.036638 | 13.199781 |

비율은 `Δnr_throttled / Δnr_periods × 100`으로 다시 계산했다. 누적 throttled 시간은 HTTP 응답 지연·서비스 중단 시간이 아니다. 1,000 VU 종료는15:55:47이라 이 측정 구간 밖이며, 1,500 VU 종료16:00:27의 후반과 2,000 VU 종료16:01:58 및 비시험 시간이 함께 들어 있다. **시험별 CPU 차분으로 분리할 수 없다.** 원래 before/after 수치와 출처는 [기존 측정 보존본](../verification/1202-load-test-results-masked.md)을 따른다.

## 6. 오후 최종 시험과 후속 AWS 화면

팀원이 게시한 원문 전사·검증표 기준으로 개선 후 1,000 VU는55,095요청·실패6·P95 200.73ms, 1,500 VU는83,183요청·실패58·1,363.49RPS로60초 PASS였다. 2,000 VU는17,896요청 중636건이 HTTP 응답 미수신(status0)으로 약12초에 자동 중단됐다. 1,500은 시험한 조건 중 최고 통과 규모이며 최대 수용량·장시간 SLA를 뜻하지 않는다. **2,000 VU의 원인을 앞선 DB 연결 한도 사고와 동일하다고 확정하지 않는다.** [팀 최종 표·원본 구분](../../cicd/verification/1202-performance-final.md).

최종 CloudWatch 화면은 같은 팀 문서의 [ALB](../../cicd/evidence/2026-12-02-performance/01-cloudwatch-alb-masked.webp), [RDS](../../cicd/evidence/2026-12-02-performance/02-cloudwatch-rds-masked.webp), [Redis](../../cicd/evidence/2026-12-02-performance/03-cloudwatch-redis-masked.webp), [EC2](../../cicd/evidence/2026-12-02-performance/04-cloudwatch-workers-masked.webp)를 재사용한다. 오후 그래프의 근사값을 오전 CLI의 정확한 표 값과 섞지 않는다. 15:55경 ELB5XX 표시점이 있으므로 오류 전체0이라고 쓰지 않는다. 실제 캡처가 추가된 뒤에도 지표 CSV·툴팁 전체는 미확보일 수 있다.

## 7. 남은 확인과 재현 자료

1. 초기 `Too many connections`의 사용자 메시지 발췌는 회수했으나 앱 오류 로그 파일 전문과 해당 시험 전후 DB 카운터 차분은 미확보다. 확보한 SQL 한도·누적값 이미지 2장을 다시 요구하지 않는다.
2. k6 원시 JSON·오후 CloudWatch 원시 지표·시험별로 정확히 맞춘 CPU before/after는 미확보다. 이미 확보한 오전461행·최종333초 기록은 재요청하지 않는다.
3. HikariCP active/pending·Redis pool exhaustion·JVM/GC·컨테이너 throttling을 같은 시간축에서 계측하면 가설을 좁힐 수 있다. 이는 제안이며 이번에 수행한 것으로 기록하지 않는다.
4. 현재 추가 부하 시험은 종료 상태다. 최대 수용량이나 원인을 확정하기 위한 새 부하·설정 변경을 이 문서화 작업에서 실행하지 않는다.
