# 2026-12-03 · CI/CD 발표 자료와 공동 부하 시험

12월 3일에는 CI/CD 발표 PDF와 공동 부하 시험 통합 시안을 검토했다. 발표 순서, 슬라이드의 수치, 개인·공동 기여를 기존 GitHub 자료와 대조했다. 아래의 실행 결과는 11월 27일~12월 2일에 기록한 실측이다.

## 강찬영 · CI/CD 발표 순서

| 발표에서 설명할 내용 | 기존 실행 근거 |
| --- | --- |
| Blue/Green 선택 이유와 배포 흐름 | 기존 공지를 제공하는 동안 후보를 검사한다. Jenkins의 커밋에서 Maven 테스트·WAR, Docker 이미지, ECR digest, 운영 `/health`의 커밋까지 추적한다. [12/02 CI #50과 운영 대조](../../cicd/verification/1202-performance-final.md) |
| 후보에서 실제 업무 기능을 확인한 방법 | 11/30 실제 JSP 게시판에서 다른 Pod로 첨부를 내려받고 원본과 SHA-256을 비교했다. GitHub 변경 감지부터 실제 전환까지 연결한 별도 시험에서는 HTTP 표본 148/148이 성공했다. [첨부 교차 검증](../../cicd/verification/1130-jsp-attachment-and-first-switch.md) · [자동 연쇄](../../cicd/verification/1130-full-cicd-auto-release.md) |
| HTTPS 전환과 실패 시 자동 복귀 | 12/02 신규 이미지 전환 23.55초는 HTTPS 154/154 시험 결과다. Descheduler 중지·복원까지 포함한 별도 합성 실패 시험에서 자동 복귀 25.09초와 HTTPS 274/274를 관측했다. [Jenkins 시험별 기록](../../cicd/verification/1202-final-release.md) |

## 공동 부하 시험과 병목 개선

| 담당 | 실제 기여 |
| --- | --- |
| 강찬영 · CI/CD | 시험 제안·설계·k6 실행, 앱 코드와 지표를 대조한 장애 분석, 개선 이미지 배포, Blue의 Redis 설정 복구, CPU Limit 비교 및 재시험 |
| 이우빈 · AWS | CloudWatch의 ALB·RDS·Redis·워커 지표, MariaDB 최대 연결 30과 연결 한도 관측, 컨테이너 CPU 통계 확인 |
| 이준호 · 서버 | Redis 연결 풀 포화 처리와 HikariCP 도입, DB 오류 로깅 개선을 [PR #63](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/63)에서 구현 |

발표 흐름은 1,000 VU에서 발생한 k6 HTTP 503 4,618건과 ALB 대상 5XX 집계 대조, MariaDB 연결 한도 확인, 앱 코드와 설정 개선, 동일 조건 재시험 순서다. Redis 풀의 순간 포화는 기존 코드 경로를 근거로 세운 가설이다. [시험 상세](../../cicd/verification/1202-performance-final.md) · [AWS 지표·SQL 확인](../../aws/operations/1202-performance-and-cpu.md)

동일한 캐시 사용 공지 목록 조회 시험에서 1,000 VU의 HTTP 503은 4,618→0건, P95는 1,550→200.73ms였다. 1,500 VU는 60초 기준을 통과했고, 2,000 VU는 HTTP 응답 미수신 636건으로 약 12초에 자동 중단됐다. 첨부 다운로드·캐시 우회·장시간 혼합 부하는 추가 확인 항목이다. [측정표](../../cicd/verification/1202-performance-observed.csv) · [마스킹 캡처 32장](../../cicd/evidence/1202-afternoon-screenshot-index.md)

## 팀 통합본 반영

- Slack 수신·전달은 팀 공통 `운영 알림 통합`에서 설명한다. AWS 파트의 CloudWatch 지표와 경보 구성, 서버·AWS·CI/CD의 개별 구현 기록은 각 파트에 남긴다. [기존 AWS 알림 검증](../../aws/operations/1202-cost-monitoring.md) · [팀 인계 이슈 #45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45)
- 통합본에서 배포와 부하 시험의 중복 화면을 정리하고, 시험별 수치와 측정 범위는 질의응답 자료에서 확인한다. [12/03 일지](../daily/1203.md)
