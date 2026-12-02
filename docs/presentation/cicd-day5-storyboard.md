# CI/CD 발표 제작 인계 — 강찬영 / SMOKER
이 파일은 PPT 제작용 소스·슬라이드 구성 가이드이며 PPT 파일 자체가 아니다. 최신 근거는 [DAY5 종합](../../cicd/verification/1202-performance-final.md). 이전 README의 Green 운영 표기는 당시 이력이며 최종은 Blue 72c29ee. 공식 진행률은 자동 패널 그대로 사용.

## 추천 슬라이드 (팀 발표에 필요한 장만 선택)
| 순서 | 핵심 제목 | 전달 메시지 / 수치 | 근거 |
|---|---|---|---|
| 1 | 문제 및 역할 | 운영 중단·분산 로그·배포 위험 → CI/CD 자동화 / 강찬영: 배포 및 검증 담당 | [팀 요구사항](../requirements/README.md), [CI/CD README](../../cicd/README.md) |
| 2 | 전체 배포 아키텍처 | GitHub → Jenkins Java17/Maven WAR → Docker/ECR digest → Ansible private EKS → Blue/Green TG → ALB HTTPS 443; RDS/EFS/Redis 및 Slack | [아키텍처](../../cicd/evidence/1202-release-architecture.svg), [오전 상세](../../cicd/verification/1202-final-release.md) |
| 3 | 무중단 전환 및 자동 복귀 | 실제 신규 전환 23.55s / guard rollback 25.09s, HTTPS 698/698 성공(3회 별도 시험의 표본 합산) | [오전 결과](../../cicd/evidence/1202-release-summary.svg), [11/30 자동 연쇄](../../cicd/verification/1130-full-cicd-auto-release.md) |
| 4 | 배포 안정성 | Descheduler 중지·복원 및 배포 lock/marker, PDB·2AZ, RBAC 7 허용/3 제한. IAM/Secret 참조 유지. 합성 실패를 실제 장애와 구분 | [DAY5 오전 상세](../../cicd/verification/1202-final-release.md), [AWS worker](../../aws/operations/1201-worker-and-descheduler.md) |
| 5 | 대표 트러블슈팅: 장애 발견 | 1,000 VU 503 4,618건 / 실패율 68.66% / 12초 자동 중단. k6와 ALB Target5XX 건수 일치 | [DAY5 오후 상세](../../cicd/verification/1202-performance-final.md) |
| 6 | 원인 추적 및 협업 | RDS max_connections30, 관측37 및 AWS 담당의 내부 로그 확인 보고. Redis8/100ms→10초 Fallback, 요청별 신규 DB 연결. Redis 포화는 가설. 강찬영 분석·이준호 PR63 수정·이우빈 지표/한도 | [PR63](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/63), [AS-IS/TO-BE](../../cicd/evidence/1202-pool-architecture.svg) |
| 7 | 개선 코드 및 배포 | Redis32, 포화/장애 분리, HikariCP4, 마스킹 로그; CI50 테스트25/25, ECR digest, Blue 전환; Redis env 누락 수정 | [CI50](../../cicd/verification/1202-ci50-excerpt.log), [오후 상세](../../cicd/verification/1202-performance-final.md) |
| 8 | CPU 실험과 실패에서 학습 | 300 VU 500m P95 20.34ms vs 1000m 25.35ms, 둘 다 0 fail. 상향 효과 미관측, 500m 복원. 신규 Pod 직후 지연 반복, 원인 미확정. 정확한 throttling delta 미확보 | [전체 CSV](../../cicd/verification/1202-performance-observed.csv) |
| 9 | 동일 조건 성능 개선 | 1,000 VU 503 4,618→0, 실패율68.66→0.0109%, P95 1550→200.73ms, 60초 완료, 55,089 HTTP200 | [성과 그래프](../../cicd/evidence/1202-performance-final.svg) |
| 10 | 검증 범위 및 운영 안전 | 1,500 VU 83,183건·1363 RPS PASS, 2,000 VU 636 status0·3.55% 실패·12초 자동 중단. Pod4 정상/DB storage UP. 한계 원인 미확정, 최대 처리량 단정 금지 | [상세](../../cicd/verification/1202-performance-final.md) |
| 11 | 운영비 및 회고 | EC2/RDS/Redis 증설 없음, CPU 500m 유지; CloudWatch 근거 및 설정 정합성 사전 검사 향후 과제 | [상세 CloudWatch](../../cicd/verification/1202-performance-final.md#5-최종-cloudwatch-증빙-사용자-캡처) |

## 발표 문장
“고부하 시험에서 503을 발견하고 k6와 CloudWatch를 대조해 백엔드 오류를 식별했습니다. RDS 연결 한도 초과에 대한 AWS 담당자의 확인과 소스 분석을 토대로 서버 담당자와 연결 처리 구조를 개선하고, CI/CD로 신규 버전을 배포했습니다. 동일 1,000 VU에서 503 0건, P95 87.05% 감소 및 60초 정상 완료를 검증했습니다. 추가 시험은 1,500 VU 통과, 2,000 VU 임계치 자동 중단까지 수행했습니다. 최대 처리량이나 전체 기능 SLA가 아닌 조회 시나리오의 관측 결과입니다.”

## 이미지 사용 지침
- 16:9, 각 장 1개 핵심 차트 + 1~2개 실제 증빙, 원본 그래프와 설정표/시각을 함께 유지. 원본 화면은 실제 사용자 캡처를 크롭하고 IP·계정·인스턴스 ID·경로 등 불투명 마스킹. 원본 로그의 수치는 보존.
- SVG는 실측 전사 기반 재구성 도식, 원본 콘솔 캡처로 표기하지 않음. 오전 SVG와 이번 신규 2개 SVG를 활용.
- 실제 초기·오후 캡처 32장은 [저장소 이미지 폴더](../../cicd/evidence/2026-12-02-performance/)에 16:9 WebP로 등록. [캡처 색인](../../cicd/evidence/1202-afternoon-screenshot-index.md)에서 슬라이드별 추천 실제 화면을 선택한다. SVG와 실제 캡처의 출처를 구분한다.
- 698/698 무중단 요청, 10~300 VU 초기 부하 26,005건, 후속 부하 테스트 수치를 서로 합산하여 하나의 시험으로 제시하지 않는다. 이전 팀 기록은 각 출처를 읽고 최신 상태와 구분.

## 대표 실제 화면 바로 보기

![개선 전 1000 VU 장애](../../cicd/evidence/2026-12-02-performance/27-before-1000-abort-masked.webp)

![개선 후 1000 VU 성공](../../cicd/evidence/2026-12-02-performance/12-final-1000-summary-masked.webp)

![2000 VU 자동 중단](../../cicd/evidence/2026-12-02-performance/16-final-2000-abort-masked.webp)
