# DAY5 실제 부하 시험·운영 캡처 색인 (32장)

실제 사용자 제공 스크린샷을 크롭한 사본. 공개 저장소용 민감정보(IP, 계정/인스턴스 ID, 로컬 경로 등)는 필요 부분을 불투명하게 가리고 픽셀에 합성했다. 16:9 비율 캔버스(1920×1080 또는 1600×900), 원본 비율 유지, WebP로 재인코딩. 그림 위 제목과 하단 출처 설명은 편집된 표지이며 원본 지표 화면을 합성해 새 결과를 만들지 않았다. 화면에서 근사치만 보이는 수치는 상세 문서의 한계를 따른다.

## 추천 발표 증빙
| 슬라이드 목적 | 실제 캡처 |
|---|---|
| 장애 발견 | [최초 1,000 VU](2026-12-02-performance/27-before-1000-abort-masked.webp), [HTTP503 분류](2026-12-02-performance/28-before-1000-status-masked.webp), [ALB 5XX](2026-12-02-performance/05-before-alb-tooltip-masked.webp) |
| 개선 효과 | [1,000 VU 요약](2026-12-02-performance/12-final-1000-summary-masked.webp), [임계치 PASS](2026-12-02-performance/13-final-1000-thresholds-masked.webp), [상태 코드](2026-12-02-performance/17-final-1000-status-codes-masked.webp), [DB 오류/Health](2026-12-02-performance/21-final-1000-health-masked.webp) |
| CPU 비교 | [500m](2026-12-02-performance/09-cpu500-A-masked.webp), [1000m](2026-12-02-performance/10-cpu1000-B-masked.webp) |
| 검증 범위 | [1,500 VU](2026-12-02-performance/15-final-1500-summary-masked.webp), [2,000 VU 자동 중단](2026-12-02-performance/16-final-2000-abort-masked.webp), [최종 health](2026-12-02-performance/22-final-2000-health-masked.webp) |
| 운영 지표 | [ALB](2026-12-02-performance/01-cloudwatch-alb-masked.webp), [RDS](2026-12-02-performance/02-cloudwatch-rds-masked.webp), [Redis](2026-12-02-performance/03-cloudwatch-redis-masked.webp), [EC2](2026-12-02-performance/04-cloudwatch-workers-masked.webp) |

## 전체 파일
| 이미지 | 증명 범위 |
|---|---|
| [01-cloudwatch-alb-masked.webp](2026-12-02-performance/01-cloudwatch-alb-masked.webp) | ALB 최종 1분 Sum/p95 |
| [02-cloudwatch-rds-masked.webp](2026-12-02-performance/02-cloudwatch-rds-masked.webp) | RDS 연결/CPU/메모리 |
| [03-cloudwatch-redis-masked.webp](2026-12-02-performance/03-cloudwatch-redis-masked.webp) | Redis HIT/MISS/연결/CPU |
| [04-cloudwatch-workers-masked.webp](2026-12-02-performance/04-cloudwatch-workers-masked.webp) | EC2 5분 CPU/크레딧, 인스턴스 식별값 제거 |
| [05-before-alb-tooltip-masked.webp](2026-12-02-performance/05-before-alb-tooltip-masked.webp) | 최초 1,000 VU Target5XX 4618 |
| [06-after-300-initial-masked.webp](2026-12-02-performance/06-after-300-initial-masked.webp) | 개선 직후 300 VU 지연 중단 |
| [07-after-300-repeat-masked.webp](2026-12-02-performance/07-after-300-repeat-masked.webp) | 300 VU 500m 반복 통과 |
| [08-cpu500-repeat-masked.webp](2026-12-02-performance/08-cpu500-repeat-masked.webp) | 300 VU 500m 반복 통과 |
| [09-cpu500-A-masked.webp](2026-12-02-performance/09-cpu500-A-masked.webp) | 500m 시험 A |
| [10-cpu1000-B-masked.webp](2026-12-02-performance/10-cpu1000-B-masked.webp) | 1000m 시험 B |
| [11-cpu500-restored-masked.webp](2026-12-02-performance/11-cpu500-restored-masked.webp) | 500m 복원 직후 지연 중단 |
| [12-final-1000-summary-masked.webp](2026-12-02-performance/12-final-1000-summary-masked.webp) | 1000 VU 최종 요약 |
| [13-final-1000-thresholds-masked.webp](2026-12-02-performance/13-final-1000-thresholds-masked.webp) | 1000 VU 임계치 PASS |
| [14-final-1500-thresholds-masked.webp](2026-12-02-performance/14-final-1500-thresholds-masked.webp) | 1500 VU 임계치 PASS |
| [15-final-1500-summary-masked.webp](2026-12-02-performance/15-final-1500-summary-masked.webp) | 1500 VU 요약 |
| [16-final-2000-abort-masked.webp](2026-12-02-performance/16-final-2000-abort-masked.webp) | 2000 VU 자동 중단 |
| [17-final-1000-status-codes-masked.webp](2026-12-02-performance/17-final-1000-status-codes-masked.webp) | 1000 VU 200/502/status0 |
| [18-final-2000-status-codes-masked.webp](2026-12-02-performance/18-final-2000-status-codes-masked.webp) | 2000 VU 200/status0 |
| [19-waiting-breakdown-masked.webp](2026-12-02-performance/19-waiting-breakdown-masked.webp) | 첫 시험 응답 대기 지연 |
| [20-after-300-cache-masked.webp](2026-12-02-performance/20-after-300-cache-masked.webp) | 첫 시험 HIT2944/2950 |
| [21-final-1000-health-masked.webp](2026-12-02-performance/21-final-1000-health-masked.webp) | DB 오류 0/0, Pod/health |
| [22-final-2000-health-masked.webp](2026-12-02-performance/22-final-2000-health-masked.webp) | 최종 Pod/health |
| [23-blue-db-pool-masked.webp](2026-12-02-performance/23-blue-db-pool-masked.webp) | DB_POOL_MAX=4 |
| [24-cpu-resource-original-masked.webp](2026-12-02-performance/24-cpu-resource-original-masked.webp) | 초기 CPU/RAM 제한 |
| [25-blue-redis-restored-masked.webp](2026-12-02-performance/25-blue-redis-restored-masked.webp) | Redis MISS/HIT 복구 |
| [26-cpu1000-db-logs-masked.webp](2026-12-02-performance/26-cpu1000-db-logs-masked.webp) | 1000m DB 오류 조회 |
| [27-before-1000-abort-masked.webp](2026-12-02-performance/27-before-1000-abort-masked.webp) | 최초 1000 VU 장애 및 임계치 중단 |
| [28-before-1000-status-masked.webp](2026-12-02-performance/28-before-1000-status-masked.webp) | 최초 1000 VU HTTP503 4618 |
| [29-before-300-masked.webp](2026-12-02-performance/29-before-300-masked.webp) | 초기 300 VU PASS |
| [30-before-10-masked.webp](2026-12-02-performance/30-before-10-masked.webp) | 초기 10 VU PASS |
| [31-before-30-masked.webp](2026-12-02-performance/31-before-30-masked.webp) | 초기 30 VU PASS |
| [32-before-100-masked.webp](2026-12-02-performance/32-before-100-masked.webp) | 초기 100 VU PASS |

[상세 검증 및 한계](../verification/1202-performance-final.md) · [발표 인계](../../docs/presentation/cicd-day5-storyboard.md) · [재구성 그래프](1202-performance-final.svg).
