# DAY5 오후 실제 캡처 색인

원본은 사용자 대화에서 제공됨. 공개용 사본은 불투명 마스킹·크롭·1920×1080 캔버스/비율 유지·PNG 재인코딩. 아래 이름은 별도 ZIP의 파일명이며 **이 PR의 바이너리 파일 링크가 아니다**. 실측 데이터와 도식은 저장소 안에서 열 수 있다. 원시 JSON·정확한 CloudWatch tooltip 데이터 미수집.

| 파일명 (별도 ZIP) | 내용 |
|---|---|
| 01-cloudwatch-alb-masked.png | ALB 최종 1분 Sum/p95 |
| 02-cloudwatch-rds-masked.png | RDS 연결/CPU/메모리 |
| 03-cloudwatch-redis-masked.png | Redis HIT/MISS/연결/CPU |
| 04-cloudwatch-workers-masked.png | EC2 5분 CPU/크레딧, 인스턴스 식별값 제거 |
| 05-before-alb-tooltip-masked.png | 최초 1,000 VU Target5XX 4618 |
| 06-after-300-initial-masked.png | 개선 직후 300 VU 지연 중단 |
| 07-after-300-repeat-masked.png | 300 VU 500m 반복 통과 |
| 08-cpu500-repeat-masked.png | 300 VU 500m 반복 통과 |
| 09-cpu500-A-masked.png | 500m 시험 A |
| 10-cpu1000-B-masked.png | 1000m 시험 B |
| 11-cpu500-restored-masked.png | 500m 복원 직후 지연 중단 |
| 12-final-1000-summary-masked.png | 1000 VU 최종 요약 |
| 13-final-1000-thresholds-masked.png | 1000 VU 임계치 PASS |
| 14-final-1500-thresholds-masked.png | 1500 VU 임계치 PASS |
| 15-final-1500-summary-masked.png | 1500 VU 요약 |
| 16-final-2000-abort-masked.png | 2000 VU 자동 중단 |
| 17-final-1000-status-codes-masked.png | 1000 VU 200/502/status0 |
| 18-final-2000-status-codes-masked.png | 2000 VU 200/status0 |
| 19-waiting-breakdown-masked.png | 첫 시험 응답 대기 지연 |
| 20-after-300-cache-masked.png | 첫 시험 HIT2944/2950 |
| 21-final-1000-health-masked.png | DB 오류 0/0, Pod/health |
| 22-final-2000-health-masked.png | 최종 Pod/health |
| 23-blue-db-pool-masked.png | DB_POOL_MAX=4 |
| 24-cpu-resource-original-masked.png | 초기 CPU/RAM 제한 |
| 25-blue-redis-restored-masked.png | Redis MISS/HIT 복구 |
| 26-cpu1000-db-logs-masked.png | 1000m DB 오류 조회 |
