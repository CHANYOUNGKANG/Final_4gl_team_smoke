# 2026-12-04 · DAY7 CI/CD 최종 발표 및 시연 준비

담당: 강찬영. 12/04 팀 결과보고서 합본 및 발표 자료 검토 기록이다. 신규 운영 변경, 배포, 부하 시험 또는 영상 촬영 완료를 의미하지 않는다.

## 오늘 확인된 산출물과 정리

- 팀 최종 발표 합본에서 CI/CD 파이프라인, Blue/Green 전환·복귀, 공동 안정성 및 부하 검증의 역할을 구분한다. 합본 등록 자료와 [AWS DAY7 정리](../../aws/operations/1204-demo-preparation.md)를 대조했다. AWS 측 기록 기준 93장 합본은 배포 47~56, 공동 검증 57~69, 회고·종료 91~93으로 구성된다.
- 자체평가 의견은 팀원별 회고로 구성하도록 요청된 상태이며 최종 수정본 완료 여부는 미확인이다.
- 발표의 핵심은 기술 나열이 아니라 선택 이유 → 구현 → 실측 → 장애 분석 및 개선 → 검증 범위와 운영 한계이다. Slack 운영 알림은 팀 공통으로 설명하되 기존 담당별 구현과 기여는 보존한다.
- 전일 발표 검토는 [PR #71](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/71)에 별도 기록되어 있다. 이번 변경은 12/04 기록이며 전일 PR을 임의 병합하지 않는다.

## 발표에 사용할 기존 실측 근거 (신규 실행 아님)

| 설명 | 근거 |
| --- | --- |
| SCM → Jenkins Maven/WAR → Docker → ECR → Ansible → EKS 후보 검증 → ALB 전환 | [11/30 자동 연쇄](../../cicd/verification/1130-full-cicd-auto-release.md): 148/148 HTTP 성공, 전환 21.97초 |
| HTTPS 신규 배포 및 합성 실패 복귀 | [12/02 release](../../cicd/verification/1202-final-release.md): 별도 세 시험 합계 698/698, 신규 전환 23.55초, guard 포함 자동 복귀 25.09초 |
| 공동 부하·장애 개선 | [12/02 상세](../../cicd/verification/1202-performance-final.md): 동일 1,000 VU에서 HTTP 503 4,618→0, P95 1,550→200.73ms. 1,500 VU 단기 PASS, 2,000 VU 조기 중단 |
| 실제 캡처·측정 자료 | [마스킹 캡처 색인](../../cicd/evidence/1202-afternoon-screenshot-index.md) · [측정 CSV](../../cicd/verification/1202-performance-observed.csv) · [발표 구성](cicd-day5-storyboard.md) |

공동 부하 시험에서 강찬영은 시험 제안·설계·실행, 장애 분석 및 개선 이미지 배포·재시험, 이우빈은 AWS 지표와 자원 관측, 이준호는 [PR #63](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/63) 앱 연결 풀 개선을 담당했다. Redis 풀 순간 포화는 가설이며, 기존 관측과 추정을 구분한다. VU는 실제 사용자 수가 아니며 통제 시험을 전체 서비스 SLA로 표현하지 않는다.

## 시연 준비 및 인계 (계획)

- AWS W05/06 공동 장면과 동일한 Git 변경 SHA, Jenkins 빌드 번호, ECR digest, 후보/운영 응답을 연결한다. [AWS 촬영 계획](../../aws/operations/1204-demo-preparation.md).
- 전환/복귀는 승인된 경우에만 실행하고 미승인 시 기존 마스킹 로그·캡처로 대체한다. 촬영을 위한 고부하·장애 재실행은 하지 않는다.
- 12/04 신규 Jenkins 실행, 운영 전환, 신규 성능 수치 및 실제 영상 녹화는 확인되지 않았다. 원본 PPT/PDF/ZIP은 전체 보안 검수가 확인되지 않아 공개 저장소에 올리지 않는다.
- 공식 점수 24/32, CI/CD 8/8 유지. 문서 보완을 신규 구현/실측으로 가산하지 않으며 evidence.json 및 자동 README 패널을 수정하지 않는다.
