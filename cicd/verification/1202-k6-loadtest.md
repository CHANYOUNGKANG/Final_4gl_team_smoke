# 2026-12-02 · DAY 5 — k6 동시 사용자 부하 시험 (10→30→100→300 VU)

**후속 기록:** 오후 1,000 VU 장애·개선·최종 1,500/2,000 VU 결과는 [DAY5 최종](1202-performance-final.md)을 참조한다. 아래는 초기 시험 당시의 기록이다.

## 목적과 시험 환경
- 로컬 Windows PowerShell에서 k6 v2.4.0 설치. 최초 명령 미인식은 Machine/User PATH 재로딩으로 해결.
- 운영 HTTPS 공지 목록 GET /notices, Green commit 9409522, EKS t3.medium 워커 2대, 활성 Pod 2개/대기 Pod 2개. Redis 활성화. ALB·RDS·EFS 기존 환경.
- 각 시험은 별도 constant-VU 60초 실행, VU별 요청 완료 후 1초 sleep, 5초 요청 timeout, redirects=0. 50/200 VU 실측은 제공되지 않아 표에서 제외. 쓰기·첨부·문의 요청 없음.
- 임시 통과 기준: HTTP 200 check 비율 >99%, http_req_failed <1%, http_req_duration P95 <1000ms. 실패율/지연 threshold 자동 중단은 10초 후 평가. SLA나 최대 수용량 기준 아님.
- 측정값 출처: 사용자 제공 k6 콘솔 스크린샷 10/30/100/300 VU. 아래 CSV는 요약 화면 전사 자료이며 원시 k6 JSON은 미수집. 300 VU 화면의 출력 파일명은 smoke-100vu-detail.json으로 표시되지만 시나리오 300 VU 및 총 요청 수로 구분.

## 실측 결과
| VU | 요청 | HTTP 200 | 실패 | RPS | 평균 ms | P50 ms | P95 ms | P99 ms | 최대 ms | HIT |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | 600 | 600 | 0 | 9.85 | 11.4 | 7.14 | 12.13 | 227.39 | 326.86 | 598/600 (99.66%) |
| 30 | 1799 | 1799 | 0 | 29.54 | 9.61 | 6.36 | 21.02 | 84.32 | 273.88 | 1774/1799 (98.61%) |
| 100 | 5978 | 5975 | 3 | 98.01 | 11.89 | 6.18 | 39.04 | 143.7 | 323.76 | 5961/5978 (99.71%) |
| 300 | 17628 | 17606 | 22 | 289.04 | 24.6 | 5.92 | 89.94 | 286.91 | 5000 | 17593/17628 (99.80%) |

![k6 처리량·P95·실패율 비교 — 콘솔 수치 기반 재구성](../evidence/1202-k6-loadtest-summary.svg)

- 총 26,005 요청 중 25,980 HTTP 200, 실패 25건, 성공률 99.9039%, 실패율 0.0961% (정수 건수 기준). 기존 무중단 시험 698건 및 Redis 운영 확인 10건은 별도.
- 모든 단계 임시 threshold PASS. 300 VU에서 289.04 RPS, P95 89.94ms, P99 286.91ms, 22/17,628 실패(0.1248%), 17,593/17,628 HIT. 콘솔 표시 성공률 99.87%, HIT 99.80%; 표시 반올림/절삭과 건수 기준 계산 차이 가능.
- 10→300 VU에서 처리량 약 29.35배, P95 상승 12.13→89.94ms. 설정한 요청 간격의 영향이 있어 최대 처리량이나 장시간 안정성, 실제 사용자 300명의 전체 페이지 이용을 증명하지 않음.
- 100 VU 직후 직접 확인: Green/Blue 2/2씩 Running, restart 0, 두 노드 분산, /health status/db/storage UP, Green 9409522. kubectl top pods -n notice는 Metrics API not available로 CPU·메모리 미측정. 300 VU 종료 후 별도 상태 화면 및 CloudWatch 수치 미확보.
- 100 VU 실패 3건 원인 미확정. 300 VU 경고에서 request timeout 및 Windows wsarecv 연결 응답 실패 확인. 5초 timeout 발생, 성공 응답만의 평균 19.48ms/P95 88.64ms. 클라이언트·네트워크·ALB·Pod 병목 중 어느 곳인지 미확정. 99.8% HIT는 서버 병목 부재의 증거가 아님.
- 동시 500 VU 이상 확대, 장시간 지속 부하, 쓰기 혼합 및 캐시 장애 동시 부하는 미실시. CloudWatch 워커 CPUUtilization/CPUCreditBalance, ALB RequestCount/TargetResponseTime/4XX/5XX, RDS CPU/Connections, Redis EngineCPU/CacheHits/Misses 및 오류 로그 상관 분석 필요. 운영 승인과 자원 여유 확인 전 추가 부하 금지.

## 재현 절차 (승인된 환경만)
원래 스크립트의 테스트 설정을 유지하고 대상 URL 필수 입력과 문서화된 VU 제한을 추가한 안전한 재현용 파일: [smoke-load.js](1202-smoke-load.js). 원본 파일 그대로의 사본은 아님.

```powershell
k6 version
$env:BASE_URL = "https://<approved-service-host>"
k6 run -e VUS=10 --summary-export=smoke-10vu.json 1202-smoke-load.js
# 각 단계 종료 후 상태/오류/리소스 확인 및 담당자 승인
k6 run -e VUS=30 --summary-export=smoke-30vu.json 1202-smoke-load.js
k6 run -e VUS=100 --summary-export=smoke-100vu.json 1202-smoke-load.js
# 300 VU는 중간 부하와 자원 여유 확인 후에만 별도 실행
k6 run -e VUS=300 --out json=smoke-300vu-detail.json --summary-export=smoke-300vu.json 1202-smoke-load.js
```

## 증빙 및 한계
- [실측 요약 CSV](1202-k6-loadtest-observed.csv), [DAY5 배포 검증](1202-final-release.md).
- 원시 JSON/CloudWatch 수치 및 실제 스크린샷 원본은 이 문서에 첨부하지 않음. SVG는 콘솔 수치 기반으로 재구성한 시각 자료. 공개 저장소에는 IP, 인증정보, 웹훅, 계정 식별자 원문 미포함.
- 애플리케이션/운영 설정이나 진행률 점수 변경 없음. 재현 스크립트는 자동 실행하지 않는다.
