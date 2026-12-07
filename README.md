![SMOKE. · KDT Final Project · 공지·자료실 인프라 전환](docs/images/team-smoke-cover.svg)

<div align="center">

# ㈜스모크 | 공지·자료실 인프라 전환

**온프레미스 보안 인프라 재구축 및 AWS 마이그레이션을 통한 무중단 배포·장애 대응 체계 구축**

KDT 최종 프로젝트　·　스모커 팀 4인　·　2026.11.21 – 12.09

[![Team progress](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/actions/workflows/project-progress.yml/badge.svg)](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/actions/workflows/project-progress.yml)
[![last commit](https://img.shields.io/github/last-commit/CHANYOUNGKANG/Final_4gl_team_smoke?label=%EB%A7%88%EC%A7%80%EB%A7%89%20%EC%BB%A4%EB%B0%8B&color=6b50dc)](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/commits/main)
[![issues](https://img.shields.io/github/issues/CHANYOUNGKANG/Final_4gl_team_smoke?label=%EC%97%B4%EB%A6%B0%20%EC%9D%B4%EC%8A%88&color=80e4cb)](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues)
[![PRs](https://img.shields.io/github/issues-pr/CHANYOUNGKANG/Final_4gl_team_smoke?label=%EC%97%B4%EB%A6%B0%20PR&color=a5b6ff)](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pulls)

[![첫날 작업표](docs/images/nav-start.svg)](docs/delivery/README.md#첫날-작업표) [![작업 이슈 열기](docs/images/nav-task.svg)](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/new?template=team-task.yml) [![시연 결과 기록](docs/images/nav-results.svg)](docs/delivery/README.md#결과-기록표)

</div>

## 최종 프로젝트 통합 시연 영상

[![SMOKE 최종 프로젝트 통합 시연 영상](https://img.youtube.com/vi/oy39zR8fQdY/hqdefault.jpg)](https://www.youtube.com/watch?v=oy39zR8fQdY)

**[▶ YouTube에서 전체 영상 시청 (17분 49초)](https://www.youtube.com/watch?v=oy39zR8fQdY)**

프로젝트 소개부터 온프레미스 서버 구축, AWS 클라우드 이관, CI/CD 및 공동 성능 검증까지 실제 시연과 내레이션을 하나의 영상으로 정리했다.

| 챕터 | 내용 |
| --- | --- |
| [00:00](https://www.youtube.com/watch?v=oy39zR8fQdY&t=0s) | 프로젝트 소개 |
| [01:53](https://www.youtube.com/watch?v=oy39zR8fQdY&t=113s) | 온프레미스 서버 및 서비스 구축 |
| [04:56](https://www.youtube.com/watch?v=oy39zR8fQdY&t=296s) | 네트워크 및 AWS 클라우드 인프라 |
| [07:36](https://www.youtube.com/watch?v=oy39zR8fQdY&t=456s) | CI/CD 및 운영 자동화 |
| [12:37](https://www.youtube.com/watch?v=oy39zR8fQdY&t=757s) | 공동 부하 테스트 및 성능 검증 |

## 지금 우리 팀

> 아래 두 패널과 활동 표는 **main에 push할 때마다, 그리고 매일 00:05(KST)** GitHub Actions가 다시 그린다. 손으로 고치지 않는다.

[![파트별 구축 진행률](docs/images/live/progress.svg)](docs/progress/README.md)

[![수행계획서 일정과 오늘 위치](docs/images/live/schedule.svg)](docs/delivery/README.md#수행계획서-일정--2026년)

<!-- smoke-activity:start -->
| 최근 커밋 | 작성자 | 시각 (KST) |
| --- | --- | ---: |
| [`b4c3670`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/commit/b4c3670e4fa92b2ff81f955f00c2d6686b0159a4) Add files via upload | CHANYOUNGKANG | 12/7 09:54 |
| [`6823476`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/commit/68234767750c22c92a90aa81f985893d47ebd9dd) Add files via upload | CHANYOUNGKANG | 12/7 09:52 |
| [`d9c8fda`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/commit/d9c8fda4d0f018846e511e4839b1b6671fb60432) Add files via upload | CHANYOUNGKANG | 12/7 09:49 |

**열린 이슈·PR**　[#56 [인계] AWS 사이트 문의 → 슬랙 알림: Secret·환경 변수·외부](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/56)　·　[#45 [인계] 운영 알림 슬랙 통합에 맞춘 요구사항·구성도 문구 변경 (SQS](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45)　·　[#29 [인계] 운영 알림 SNS → SQS 수신 경로 (배포·롤백·CloudW](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/29)　·　[#11 [인계] 온프레미스 DB 주소 대역 확정 및 AWS 공지 앱 배포 조건 ](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)　·　[#1 팀 구축 진행률 · 구현 근거와 시연 기록](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)

**작업 브랜치 49개**　[`aws/eks-day1-handoff-record`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/aws/eks-day1-handoff-record)　[`aws/woobin-day1-jenkins-ec2`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/aws/woobin-day1-jenkins-ec2)　[`aws/1202-load-test-evidence`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/aws/1202-load-test-evidence)　[`chore/security-automation`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/chore/security-automation)　[`cicd/alb-release-integration`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/cicd/alb-release-integration)　[`cicd/auto-handoff-image-revision`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/cicd/auto-handoff-image-revision)　[`cicd/chanyoung-day1-first-build`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/cicd/chanyoung-day1-first-build)　[`cicd/day2-evidence`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/cicd/day2-evidence)　[`cicd/day2-final-records`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/cicd/day2-final-records)　[`cicd/day3-jsp-live-evidence`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/cicd/day3-jsp-live-evidence)　[`cicd/day6-presentation-review`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/cicd/day6-presentation-review)　[`cicd/day7-final-presentation-and-demo`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/cicd/day7-final-presentation-and-demo)

<sub>12/7 09:54 KST 기준 · main push와 매일 00:05에 갱신</sub>
<!-- smoke-activity:end -->

<details>
<summary><b>점수표 텍스트로 보기</b> · 산정 기준과 근거 파일</summary>

<!-- smoke-progress:start -->
**전체 구축 진행률 75.0%**　·　24/32점

| 파트 | 점수 | 진행률 |
| --- | ---: | ---: |
| 강민서 · 네트워크 | 1/8 | 12.5% |
| 이준호 · 서버 | 7/8 | 87.5% |
| 이우빈 · AWS | 8/8 | 100.0% |
| 강찬영 · CI/CD | 8/8 | 100.0% |
<!-- smoke-progress:end -->

파트마다 이정표 4개, 이정표별로 **구현 근거 1점 + 실행 근거 1점**. 업무 브랜치를 push하면 Actions 실행 요약에 그 브랜치 점수가 나오고, main 점수는 위 패널과 [이슈 #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)에 모인다. [산정 기준](docs/progress/README.md) · [브랜치별 기록](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/actions/workflows/project-progress.yml)

</details>

## DAY5 성능 장애 개선 · CI/CD 발표 자료

[12/02 일일 기록](docs/daily/1202.md) · [상세 장애 분석·실측](cicd/verification/1202-performance-final.md) · [발표 제작 인계](docs/presentation/cicd-day5-storyboard.md). 인프라 증설 없이 동일 1,000 VU 503 4,618→0, P95 1,550→200.73ms, 1,500 VU 60초 PASS, 2,000 VU 자동 중단. 최신 운영 Blue 72c29ee, CPU 500m 유지. 공식 진행률 자동 패널은 변경하지 않음.

## 프로젝트 관리 · 검증 및 다음 작업

<!-- smoke-management:start -->

**DAY5 최종 대조 · 2026-12-03 00:09 KST** — [12/02 일지](docs/daily/1202.md). 공식 24/32점(75.0%), AWS2 +1; 기존 자동 패널과 Issue #1 일치. 아래 과거 기록은 보존한다.

| 담당 | DAY5 확인 | 남은 검증 |
| --- | --- | --- |
| 강민서 · 네트워크 | 기존 1/8 유지, 홈페이지 3인 문구 반영 | #26 열림, #45 공식 범위 합의 및 TGW 채택 미확인 |
| 이준호 · 서버 | 7/8 유지, #63 Redis 풀/HikariCP 개선, #67 수집기 장애·복구 Slack, 백업 사본 4/4 해시, 문의 실제 수신 | 최신 백업 사본 11/27, 보충 실행·Persistent timer·DB 서비스 감시·SRV4 합의 |
| 이우빈 · AWS | 8/8, 실제 Ansible RBAC 7허용/3차단, IAM 443 허용/80 implicitDeny, HTTPS 공동 검증, 비용 Slack 및 Budgets 실제80% 수신 | 예약 비용 호출, 나머지 임계값, 임시 IAM 회수, 지원 요금, 최종 IaC, S3 예약 중지·Redis HA 비활성 |
| 강찬영 · CI/CD | 8/8 유지, HTTPS 전환/복귀 698/698, guard 정상 복원, 고부하 장애 분석·배포·재시험 | 강제 종료 복원, 환경 설정 영속화, 신규 Pod 지연·2000 VU 원인, OFF/ON 동일 조건·첨부/캐시 우회 검증 |

- [HTTPS/guard](cicd/verification/1202-final-release.md): 세 시험 270/270·274/274·154/154, 전환 22.52/23.38/23.55초, 합성 실패 자동 복귀 25.02/25.09초. 후보 준비 전체 및 자연 장애 SLA 아님. CI #45 19/19, #50 25/25; 최신 운영 Blue 72c29ee, Green 9409522 대기, Pod4 Running/restart0.
- [성능 개선](cicd/verification/1202-performance-final.md): 동일 1000 VU 503 4618→0, 실패율 68.66→0.0109%, P95 1550→200.73ms, 60초 PASS. 1500 VU 83183건/58실패 PASS, 2000 VU 636 응답 미수신으로 12초 중단. 인프라 증설 없이 Redis 풀32·DB 풀4 및 CPU500m 유지. 연결 한도 및 풀 포화 가설은 증거 범위 구분; VU는 실제 사용자 수 아님.
- [서버 검증](server/verification/1202-ops-check.md) · [AWS 권한](aws/infrastructure/1202-permissions-and-release.md) · [비용](aws/operations/1202-cost-monitoring.md): 수집기 중단은 VM 장애 아님. 예산 $20 대비 이번 달 $33.52, 누적 $80.24(지원 $29.97 포함), 추정 잔여 $79.76은 실제 잔액 아님. 예약 호출 미확인.
- PR #57–63, #65–69 병합, #64 Draft 열림, #23·25 Draft 열림, #26·41·50·51 열림. #66 캡처32장, #69 캡처21장 및 원문 보완은 중복 가산하지 않음. #45 공식 범위·알림 합의 대기. 12/03 D-6, 12/05 연동, 12/07 통합 검증 및 발표 시작 가능, 12/09 제출. 정확한 발표일 미확인.


**DAY4 최종 대조 · 2026-12-02** — [12/01 일지](docs/daily/1201.md). 공식 점수는 자동 패널 기준. 아래 기록은 과거 이력으로 보존한다.

| 담당 | DAY4 확인 | 남은 검증 |
| --- | --- | --- |
| 강민서 · 네트워크 | 기존 근거 유지 | #26 열림, 신규 실측 및 공식 범위 변경 미확인 |
| 이준호 · 서버 | 기존 Slack 통합 유지 | 예약 백업·실패 알림·#45 합의, DAY4 신규 증빙 미확인 |
| 이우빈 · AWS | ACM/TLS, 통제 워커 교체, PDB/Descheduler 재분산 | 실제 443 전환/복귀, 비용·권한·최종 Helm values |
| 강찬영 · CI/CD | #52 HTTPS VERIFY, Ansible/Jenkins 성공, 12 tests | 실제 443 전환/복귀, 실제 역할 권한, 공유 lock/suspend, Redis 비교·운영 전환 |

- [HTTPS 인계](cicd/verification/1201-https-handoff.md): HTTP301→HTTPS200, TLS verify0, Jenkins VERIFY 약22초, Blue/Green 각 Ready2/Healthy2. 읽기 전용이며 실제 배포·전환 아님.
- [워커·재분산](aws/operations/1201-worker-and-descheduler.md): 신규 Ready38초, 기존 목록 제외95초, HTTPS294/294. 사전 비운 노드 교체이며 CSV는 목록 제외 10초 전 종료. 슬롯별 eviction1 후 각2/2·2AZ, 성공 예약 Job3개 eviction0(연속 3회 단정 금지).
- [권한 인계](aws/infrastructure/1201-https-and-rbac.md): 그룹 impersonation 허용7/7·차단3/3, IAM simulation 443 allowed/80 implicitDeny(지역 context 누락). 실제 Ansible 역할 재검증 및 443 변경 미확인.
- PR #52–55 병합(6/10/9/29파일), #54–55 증빙 보완 중복 가산 없음. [캡처 14장 색인](aws/verification/1201-source-index.md). #50–51·#26·#41 열림, #23·#25 Draft. #45 범위/알림 합의 대기, TGW 채택 미확인.
- 12/02 우선순위: 실제 역할 권한, HTTPS443 전환·복귀, Descheduler 충돌 방지; Redis 비교·운영 전환, 비용·알림 후속. 12/05 연동, 12/07 통합 검증, 12/07~09 발표(정확한 날짜 미확인).


**DAY3 최종 대조 · 2026-12-01** — [11/30 일지](docs/daily/1130.md). 공식 점수는 위 자동 패널 기준. 아래 DAY2 및 오전 기록은 당시 이력으로 보존한다.

| 담당 | DAY3 확인 결과 | 남은 검증 |
| --- | --- | --- |
| 강민서 · 네트워크 | 기존 VLAN/라우팅 근거 유지 | #26 미병합, 신규 실측 미확인; #45에 네트워크 제외·3인 체제 보고, 공식 범위 변경 합의 확인 필요 |
| 이준호 · 서버 | 백업 Slack, Grafana CPU·메모리·exporter 장애/복구, AWS 경보 수신 | 예약 백업·실패 알림·디스크, SRV4 인수 기준 합의 |
| 이우빈 · AWS | CloudFront/OAC, 예약 동기화24초, RDS PITR Available12분35초, S3 버전 복구, 경보7·대시보드11·ASG Healthy2 | HTTPS/ACM, 실제 워커 교체, 비용 경보, CronJob 운영 재개, 임시 권한 회수 |
| 강찬영 · CI/CD | 실제 JSP 자동 CI→후보 배포→ALB 전환, 자동 복귀, Slack, Redis 후보 HIT/Fallback | Redis 정식 비교·운영 전환, HTTPS 대응, 워커 시험 협업, 시험 데이터 정리 |

- [실제 JSP 자동 연쇄](cicd/verification/1130-full-cicd-auto-release.md): CI #25→신규 Blue→전환21.97초, HTTP148/148, 하위 잡6분57초. [합성 실패 롤백](cicd/verification/1130-jsp-live-rollback.md): 전환21.69초·복귀23.93초, HTTP262/262. 별도 시험 합계410/410이며 전체 무중단 보장은 아님.
- [Redis 후보](cicd/verification/1130-redis-live-candidate.md): CI #28 JUnit16/16, OFF/ON 각8/8, ON100/100 HIT 평균15.61ms·P95 51.46ms, 격리 Fallback4/4. 운영 Blue 유지, 정식 비교 및 전환 미완료.
- [AWS 증빙](aws/verification/1130-day3-evidence.md) 및 [서버 Slack](server/verification/1130-slack-alert-check.md): 강제 ALARM/OK 수신은 실제 장애와 구분. Cost Explorer $34.15와 Budgets $0 불일치 원인 미확정. RDS 복원 시간은 전체 서비스 RTO 아님.
- PR #34–40, #42–44, #46–49 병합 확인; #41·#26 열림, #23·#25 Draft 열림. #49는 #48 실적의 증빙 보완으로 중복 가산하지 않음. [#45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45) Slack/네트워크 범위 합의 대기; 기존 공식 산정 기준 유지. TGW 채택 미확인.
- 다음 우선순위: 12/01 Redis 비교·워커 장애 실측·예약 백업 확인·#45 합의, 12/03 기존 네트워크 WBS 목표, 12/05 AWS/CI/CD 연동, 12/07 통합 검증, 12/07~09 발표(정확한 날짜 미확인).

**DAY3 12:43 실측 업데이트** — [실제 JSP 자동 전환·복귀](cicd/verification/1130-jsp-live-rollback.md) · [DAY3 일지](docs/daily/1130.md). 12:43 실제 JSP Jenkins ROLLBACK_TEST SUCCESS: Green→Blue 21.69초, 합성 실패→Green 자동 복귀 23.93초, HTTP 262/262(실패0), CSV·로그 아카이브, Slack 발송 성공. CICD4 실행 근거 등록. 전체 Git→CI→DEPLOY_SWITCH 자동 호출 및 신규 후보 배포 실측은 별도; 워커 장애·HTTPS·테스트 데이터 정리 미확인. 아래는 앞선 시점의 기록.

**DAY3 오전 업데이트 · 2026-11-30** — [일일 기록](docs/daily/1130.md) · [실제 JSP CI #18](cicd/verification/1130-notice-ci-build-18-auto.log) · [Green 기능 검증/AWS 인계](cicd/verification/1130-green-functional-check.md). 실제 JSP SCM 자동 빌드/ECR, Green 2 Pod health·TG·RDS/EFS·교차 Pod CRUD 및 기존 첨부 확인 기록, Slack #34 병합 완료. AWS 예약 동기화 24초·CloudFront/OAC 성공 인계, CronJob 정지. 실제 양쪽 JSP 전환·복귀/신규 첨부/자동 CD 연쇄·도메인 HTTPS 미확인. DAY2 아래 기록은 당시 상태로 보존한다.

**DAY2 실적 · 2026-11-28 사후 검수 기준** — 11/27 작업에 대한 증빙 보완이며 11/28 신규 구축으로 중복 계산하지 않는다. 공식 점수 및 D-day는 위 자동 갱신 패널을 기준으로 한다.

| 담당 | 확인된 작업 | 미확인 / 다음 작업 |
| --- | --- | --- |
| 강민서 · 네트워크/PM | DAY1 VLAN·SVI·HSRP 기반, 관리망 ICMP 5/5, 인접 WAN 응답 | DAY2 신규 장비 실측 없음; VLAN20 중복·L2·CPU hog·Core2/HSRP901, ACL/NAT/VPN/IDS·절체 |
| 이준호 · 서버 | Ansible 3대, root 차단, 중앙 로그, 백업 복구·해시, 운영 메일, Prometheus 3/3 | 예약 백업·실패 알림·SNS/SQS/IDS 통합 수신, 최종 앱 재검증 |
| 이우빈 · AWS | EKS 2AZ Ready, HTTP ALB 양쪽 TG Healthy2, RDS 14/1/6 및 digest, EFS/S3 SHA 일치, 직접 접근 403, 수동 동기화 완료 | HTTPS/ACM·CloudFront/OAC, 예약 CronJob 실행, 실제 JSP 기능, 워커/ASG·CloudWatch·비용 |
| 강찬영 · CI/CD | Jenkins WAR·ECR digest, 실제 JSP CI #8 수동 30초·JUnit 8/8, Plan 20 tests, 정적 배포·전환/복귀, 실제 Green patch | 최신 JSP SCM 자동 빌드·rollout/readiness/TG·DB/EFS 업무 검증·실제 두 버전 전환/복귀·SNS·CSV 원본 |

**공동 실측 범위** — 정적 Release #5 전환 확인 20.23초·복귀 확인 21.56초, 180초 동안 341/341 HTTP 응답 성공(실패 0). 합성 실패 시험이며 실제 JSP 무중단 배포 또는 실제 Pod 장애/RTO가 검증된 것은 아니다. 17:24 실제 Green patch 적용 후 최종 업무 기능·TG 상태는 미확인. 검증 및 승인 전 ALB 전환 금지.

**PR 상태 (11/28 확인)** — [#27](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/27), [#28](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/28), [#30](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/30), [#31](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/31), [#32](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/32), [#33](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/33) 병합; #24 미병합 종료(#30 대체); [#26](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/26) 열림, [#23](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/23)·[#25](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/25) Draft 열림. [#11 DB/앱 인계](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11) · [#29 운영 알림](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/29).

**기술 기준** — 팀 표준은 JSP `notice.war`, 앱 Java 17/Tomcat 10.1, Jenkins 서비스 Java 21, Maven 3.8.7, MariaDB 10.11.19, linux/amd64·UID/GID 1500. 레퍼런스 앱과 실제 앱을 구별한다. 네트워크 범위 축소·제외 및 Transit Gateway 채택은 팀 확정 근거가 없어 미확인(기존 범위 유지). 기존 구축 완료와 DR 실측을 우선한다.

| 목표일 | 우선순위 / 완료 기준 |
| --- | --- |
| 11/30 | P0 실제 Green 검증, 최신 CI 자동 실행, 네트워크·알림 인계 |
| 12/03 | 기존 WBS 네트워크·보안 종료 목표; HTTPS·동기화 병행 |
| 12/05 | AWS 및 CI/CD 연동 종료 목표 |
| 12/07 | 통합·장애 실측 종료 목표 (요청 실패 수·롤백·워커 복구·비용) |
| 12/07~12/09 | 발표·최종 보고서 및 자료 제출; 정확한 발표일 미확인, D-day는 12/09 종료 기준 |

[DAY2 최종 회의록](docs/daily/1127-meeting.md) · [일일 작업 기록](docs/daily/) · [공식 산정 규칙](docs/progress/README.md) · [WBS 및 시연 기록](docs/delivery/README.md) · [공식 점수 #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)

미확인은 실패 또는 미수행과 동일하지 않다. 공식 점수는 16개 이정표의 0/1/2점 기준이며 PR 병합·제출 증빙과 독립적인 운영 검증을 구분한다.
<!-- smoke-management:end -->

## 작업 시작하기

| 순서 | 할 일 | 바로가기 |
| :---: | --- | --- |
| 0 | 보안 규칙과 AI 도구 작업 규칙 확인 | [팀 보안 규칙](#팀-보안-규칙) · [AGENTS.md](AGENTS.md) · [SECURITY.md](SECURITY.md) |
| 1 | 오늘 내 작업과 다음 파트에 넘길 결과 확인 | [첫날 작업표](docs/delivery/README.md#첫날-작업표) · [일일 기록](docs/daily/) · 파트별 `WORKLOG.md` |
| 2 | 작업 이슈 열기 (파트·요구사항·이정표 선택) | [작업](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/new?template=team-task.yml) · [인계 요청](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/new?template=handoff.yml) · [막힘·장애](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/new?template=blocker.yml) |
| 3 | 브랜치를 만들고 내 파트 폴더에서 작업 | 아래 명령 · [작업 양식](docs/templates/) |
| 4 | PR에 이슈 번호와 확인 결과를 적고 main에 병합 | [PR 체크리스트](.github/PULL_REQUEST_TEMPLATE.md) |
| 5 | 실행 결과를 `evidence.json`에 등록하면 점수 +1 | [등록 방법](docs/progress/README.md#실행-근거를-올리는-방법) · [측정 기록 이슈](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/new?template=demo-result.yml) |

```bash
git clone https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke.git && cd Final_4gl_team_smoke
git switch -c cicd/first-war-build          # <파트>/<작업이름>: network·server·aws·cicd
git add cicd/ && git commit -m "cicd: first WAR build"
git push -u origin cicd/first-war-build     # push하면 Actions가 이 브랜치 점수를 계산
```

**팀원 작업 브랜치 (11/26 시작)**　모두 최신 `main`에서 만들었다. 작업이 끝나면 PR을 열고, 병합 후 브랜치는 지운다.

| 담당 | 브랜치 | 첫날 할 일 |
| --- | --- | --- |
| 강민서 | [`network/minseo-day1-topology`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/network/minseo-day1-topology) | VLAN·서버 위치·허용 방향 확정, [IP 대역표](docs/architecture/ip-plan.md) 확정 |
| 이준호 | [`server/junho-day1-app-handoff`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/server/junho-day1-app-handoff) | [앱 인계표](app/README.md) 6개 항목 채우기 |
| 이우빈 | [`aws/woobin-day1-jenkins-ec2`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/aws/woobin-day1-jenkins-ec2) | Jenkins EC2(퍼블릭 `10.100.1.0/24`)·SG·IAM 역할 준비 |
| 강찬영 | [`cicd/chanyoung-day1-first-build`](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/tree/cicd/chanyoung-day1-first-build) | Jenkins 첫 빌드 · 커밋 SHA 대조 |

```bash
git fetch origin && git switch network/minseo-day1-topology   # 내 브랜치 이름으로
```

**일정**　11/26 첫 WAR 빌드 → 12/5 AWS·배포 연동 → 12/7 통합 검증 → 12/9 최종 보고서·발표. [전체 일정과 인계표](docs/delivery/README.md)

## 팀 보안 규칙

이 공개 저장소에 작업하는 팀원과 AI 도구는 코드 작성, 작업일지 정리, 캡처·PPT 제작을 시작하기 전에 이 규칙을 읽고 적용한다. 새 ChatGPT·Claude 세션에서도 저장소의 최신 README를 먼저 확인한다. 개인 작업 브랜치, 커밋, PR·이슈와 댓글, Actions 로그·아티팩트, 시연 자료에도 같은 기준을 적용한다.

### 자격 증명과 환경값

| 범위 | 저장소에 올리기 전 기본 처리 |
| --- | --- |
| **AWS** | AWS Access Key ID, Secret Access Key, STS 세션 토큰, AWS 자격 증명 파일은 커밋·출력 금지. EC2의 Jenkins는 필요한 권한만 부여한 IAM 역할을 사용하고 GitHub Actions에서 AWS에 접근할 때는 저장소와 브랜치 또는 환경으로 신뢰 범위를 제한한 OIDC 역할을 사용한다. 장기 키가 불가피하면 담당자가 승인된 비밀 저장소에서 관리한다. [AWS 액세스 키 지침](https://docs.aws.amazon.com/IAM/latest/UserGuide/securing-access-keys.html) |
| **CI/CD·컨테이너** | SSH 개인키·PEM, GitHub PAT, Jenkins API 토큰, 웹훅 공유 비밀, 레지스트리 토큰, kubeconfig와 Kubernetes Secret 원본을 제외한다. Jenkins Credentials·GitHub Actions Secrets·승인된 비밀 저장소에서 실행 시 주입하고 Jenkinsfile·워크플로에는 자격 증명 ID와 변수명만 적는다. Docker 이미지, 빌드 인자, 로그에 비밀값을 남기지 않는다. |
| **서버·DB·메일** | Linux·Tomcat·MariaDB·RDS·Redis·SMTP 및 메일 계정의 인증 정보와 TLS 개인키는 비밀 저장소에서 관리한다. 실제 DB 덤프, 운영 메일 원문, 사용자 파일은 공개하지 않는다. 재현에는 샘플 데이터와 마스킹한 결과를 사용한다. |
| **네트워크·보안** | IPsec PSK, 장비 로그인·enable 비밀번호, SNMP 커뮤니티 문자열, 원본 장비 설정·패킷 캡처·보안 로그의 민감값을 제외한다. 공개 구성도와 증빙은 예시 주소를 쓰고 VLAN·ACL·라우팅은 필요한 설명과 검증 결과만 남긴다. |
| **환경별 설정** | 관리용 IP·호스트명·포트, DB 엔드포인트, AWS 계정·리소스 식별자는 환경 설정으로 분리하고 공개 자료에는 승인된 서비스 주소 또는 예시값을 사용한다. 코드는 `DEPLOY_HOST`, `DEPLOY_PORT`, `DB_HOST` 등으로 값을 받는다. `.env.example`에는 가짜 값만 두고 실제 `.env`와 로컬 인증 파일은 버전 관리에서 제외한다. |

관리 접속은 승인된 관리망이나 Bastion 경로를 쓰고, 방화벽 ACL·AWS 보안 그룹·IAM은 필요한 출발지와 권한만 허용한다. Jenkins 관리 화면, SSH, DB 관리 포트의 인터넷 전체 허용은 금지한다.

### 작업일지·캡처·PPT 게시 전

1. **코드와 설정에서 먼저 치환한다.** 실제 비밀값이 포함된 입력을 받으면 코드·명령 예시·일지에 복사하지 않고 자격 증명 참조나 변수명으로 바꾼다. 환경 변수로 주입한 비밀값도 셸 추적과 디버그 출력에서 제외한다.
2. **증빙을 확인한다.** 터미널·Jenkins 콘솔·AWS 콘솔·주소창·QR 코드에 표시된 토큰, 관리 주소, 계정 정보, 개인정보를 확인한다. 원본과 별도로 잘라내거나 해당 영역을 불투명하게 가린 사본을 만들고, 내보낸 PNG·PDF·PPT를 다시 열어 확인한다. PPT의 원본 이미지, 발표자 노트, 숨은 슬라이드에도 민감값을 남기지 않는다.
3. **커밋·푸시 전에 확인한다.** 스테이징된 파일 목록과 diff를 확인하고 이미지·문서·압축파일은 실제 내용도 확인한다. 사용 가능한 비밀값 검사나 GitHub 푸시 보호 경고가 있으면 원인을 확인하고, 민감값이 남은 파일은 수정한 뒤 게시한다. 일지와 PR에는 검증 결과와 마스킹한 증빙만 링크한다.

### 자동 검사

모든 push·PR에서 **gitleaks**가 비밀값을 검사하고, PR에서는 워크플로·Dockerfile·Kubernetes 매니페스트 형식과 코드 속 IP 주소를 확인한다. 로컬에서는 `pip install pre-commit && pre-commit install` 후 커밋할 때마다 같은 검사가 돈다. 세부 절차는 [SECURITY.md](SECURITY.md).

### 민감값이 공개된 경우

팀과 해당 계정 담당자에게 즉시 알리고 노출된 키·토큰·비밀번호를 폐기·교체한다. SSH 키라면 서버의 기존 공개키 등록도 제거한다. AWS 키는 사용 중지 후 CloudTrail과 비용·리소스 변경을 확인하고, 필요하면 해당 자격 증명으로 발급된 세션도 차단한다. 이어서 공개 파일·PR·로그·아티팩트와 영향을 받은 Git 이력을 확인해 담당자와 정리한다. 노출 신고나 이슈에는 비밀값 원문을 붙이지 않는다. [AWS 자격 증명 노출 대응](https://aws.amazon.com/blogs/security/what-to-do-if-you-inadvertently-expose-an-aws-access-key/)

## 팀 워크스페이스

담당자 카드를 누르면 파트별 체크리스트가 열린다. 공지 웹앱을 넘기거나 빌드할 때는 [공용 앱 폴더](app/)의 인계표를 본다.

| 온프레미스 | AWS · 배포 |
| :---: | :---: |
| [![강민서 · PM · 네트워크 보안](docs/images/role-network.svg)](network/)<br>✉  [ehdanfqnd@naver.com](mailto:ehdanfqnd@naver.com) | [![이우빈 · AWS 클라우드 · 이관](docs/images/role-aws.svg)](aws/)<br>✉  [woobin6318@gmail.com](mailto:woobin6318@gmail.com) |
| [![이준호 · Linux 서버 · 운영 메일](docs/images/role-server.svg)](server/)<br>✉  [dlwnsgh7789@gmail.com](mailto:dlwnsgh7789@gmail.com) | [![강찬영 · CI/CD · 블루그린 배포](docs/images/role-cicd.svg)](cicd/)<br>✉  [chanyoungcplus@gmail.com](mailto:chanyoungcplus@gmail.com) |

## 프로젝트 소개

직원이 공지를 올리고 외부 사용자가 첨부파일을 내려받는 동안, 본사 서버 한 대가 사내 업무와 외부 서비스를 모두 처리한다. 웹 서버에 비정상 접근 흔적이 남아도 로그가 흩어져 경로를 추적하기 어렵고, 새 버전을 배포하려고 Tomcat을 재시작하면 읽던 공지도 끊긴다.

스모커 팀은 **사내망을 접근 목적별로 분리하고, 외부 공지·자료실을 AWS 두 가용 영역으로 이전**한다. 고객이 계속 쓰던 글과 파일을 보존하고, 배포 중에도 같은 주소에서 공지를 읽을 수 있게 하는 것이 목표다.

## 배포 흐름 미리보기

[![ALB가 Blue에서 검증된 Green으로 전환한 뒤, 운영 검사 실패로 Blue에 복귀하는 설계 애니메이션](docs/images/blue-green-flow.gif)](https://smoke-release-lab.chanyoungcplus.chatgpt.site)

**[▶ 브라우저에서 시뮬레이터 열기](https://smoke-release-lab.chanyoungcplus.chatgpt.site)** · [오프라인 버전 다운로드 (.zip)](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/raw/refs/heads/main/docs/demo/smoke-demo.zip) · [소스 보기](docs/demo/index.html) · [원본 설계 화면](docs/images/blue-green.png)

시뮬레이터에서 시나리오를 고른다. 인터넷 연결이 없는 발표장에서는 오프라인 버전의 `index.html`을 연다. 발표 때는 **한 단계 진행**으로 멈춰 설명하거나 재생 속도를 바꿀 수 있다. 애니메이션은 배포 설계를 설명한다. 실제 측정값은 [시연 기록표](docs/delivery/README.md#결과-기록표)에 남긴다.

| 선택 | 검사 결과 | 사용자가 접속하는 버전 |
| --- | --- | --- |
| 정상 배포 | Green에서 공지 작성·조회 성공, 전환 후 운영 주소에서도 확인 | Blue → Green |
| 전환 전 검증 실패 | Green 전용 경로에서 공지 조회 실패, Jenkins가 전환 차단 | 처음부터 끝까지 Blue |
| 전환 후 자동 롤백 | 운영 주소에서 오류 감지, 이전 대상 그룹 복귀 후 재검사 | Blue → Green → Blue |

## 시스템 아키텍처

[![㈜스모크 전체 아키텍처: GNS3 본사·지사 네트워크, Linux 서버 VM, AWS, CI/CD와 흐름 6개 (IP 표시)](docs/images/architecture.svg)](docs/architecture/README.md)

<sub>팀 아키텍처 대시보드의 구성도를 IP 표시 모드로 내보낸 그림이다. 점선 흐름은 움직이며, 번호는 아래 표의 흐름과 같다.</sub>

**주소 계획**　본사 `10.0.0.0/16` · 지사 `10.1.0.0/16` · AWS VPC `10.100.0.0/16` · GNS3 공인 역할 `198.51.100.0/24`　→ [IP 대역 · 통신 허용표](docs/architecture/ip-plan.md) · [구성도 생성 스크립트](tools/readme/architecture.js) · [이전 설계 화면](docs/images/architecture.png)

| # | 흐름 | 서비스가 동작하는 방식 |
| :---: | --- | --- |
| 1 | **사용자 요청** | 외부 사용자 → Route 53 → ALB(HTTPS 443, 퍼블릭 `10.100.1·2.0/24`) → 운영 중인 EKS 버전의 Pod `:8080` → RDS·Redis. 첨부파일은 CloudFront가 비공개 S3에서 제공한다. |
| 2 | **데이터 이관** | 데이터 서버 `10.0.40.10`의 MariaDB 덤프를 Bastion(실습 PC IP/32만 SSH) 경유로 RDS에 복원하고, 첨부는 `aws s3 sync`로 S3에 올린다. 전후 건수·대표 본문·SHA-256을 대조한 뒤 주소를 전환한다. |
| 3 | **무중단 배포** | Jenkins(퍼블릭, Poll SCM)가 테스트·WAR 빌드 → 커밋 태그 이미지를 ECR에 push → Ansible EC2(프라이빗 앱)가 Green 배포 → 공지 작성·조회 성공 시 ALB 전환, 실패 시 Blue로 롤백. |
| 4 | **지사 접근 통제** | 지사 PC `10.1.10.100` → pfSense → IPsec → ASA. 서비스망 VLAN 30만 허용하고 관리망 VLAN 20·서버팜 VLAN 40은 차단한다. |
| 5 | **운영 알림** | Snort·백업은 메일 서버 `10.0.30.10:25`로 바로, CloudWatch·Jenkins는 SNS → SQS에 쌓이면 메일 서버가 HTTPS로 가져온다. 들어오는 포트는 열지 않는다. |
| 6 | **모의해킹 점검** | Kali `203.0.113.50` → ISP → Edge → ASA(80·443만, NAT ② `.140 → 10.0.30.10`). Core SW-2가 VLAN 30을 SPAN으로 Snort에 복사해 탐지하고, ASA `shun`으로 차단 후 재공격 실패를 확인한다. |

## 기술 스택과 파트 간 인계

| 파트 | 주요 기술 | 다음 파트에 전달할 것 |
| --- | --- | --- |
| 네트워크·보안 | GNS3, Cisco ASA, pfSense, VLAN, IPsec, Snort | 서버망 위치, 허용 경로, 허용·차단 및 탐지 기록 |
| 서버·메일 | Rocky Linux, Nginx, Tomcat, MariaDB, Ansible, Postfix, Roundcube | 앱 소스와 빌드 버전, DB 덤프, 첨부 해시 목록, 운영 메일 수신 기록 |
| AWS 클라우드 | VPC, EKS, ALB, RDS, S3, CloudFront, EFS, Redis, CloudWatch | 후보 검증 경로, 대상 그룹, 전환·복귀 방법, 이관 대조 결과 |
| CI/CD | GitHub Webhook, Jenkins, Maven, Docker, ECR, Ansible, Kubernetes | 커밋별 WAR·이미지 식별자, 정상 전환·롤백 로그, 연속 조회 결과 |

### 팀 버전과 실행 환경

2026-11-26 기준. **기준안**은 수업 기록에서 고른 첫 통합 빌드의 출발점이다. **저장소 설정**은 현재 파일에 적힌 값이고, **확인 대기**는 담당자가 실제 앱·인프라에서 확인할 값이다.

| 담당 | 항목 | 기준안 · 저장소 설정 | 확정할 때 확인할 것 |
| --- | --- | --- | --- |
| 서버 · CI/CD | Java / Maven | Jenkins JDK **21**, Maven **3.9.16** 기준안. 11/16 실습은 Amazon Corretto 21 사용 | Jenkins 에이전트에서 `mvn -version`으로 Maven과 JVM을 함께 확인. 앱의 Java 컴파일 대상은 준호가 전달한 POM 기준 |
| 서버 · CI/CD | Tomcat / WAR | 컨테이너 기준안 **Tomcat 11.0.29**. 11/24 실습 산출물은 `4glapp-1.0-SNAPSHOT.war`. 10/30 게시판 실습은 **Tomcat 10.1.61** 사용 | 최종 공지 앱의 Tomcat 호환 버전·WAR 이름·공지 조회 경로는 확인 대기. Jenkins는 `target/*.war`와 SHA-256을 보관 |
| 서버 · AWS | MariaDB / RDS | **MariaDB 10.11 계열** 기준안. 10/30 RDS 실습 엔진 **10.11.19**, 앱 JDBC 드라이버 **3.3.2** | 준호가 원본 DB의 `SELECT VERSION()` 결과를 전달하고 우빈이 RDS의 실제 엔진 버전과 대조 |
| 서버 · AWS | DB 문자셋 / 정렬 규칙 | **`utf8mb4` / `utf8mb4_unicode_ci`** 기준안. 수업 게시판 DB와 테이블에 사용 | 이관 전후 `SHOW CREATE TABLE` 결과 및 한글 공지 본문 대조 |
| AWS · CI/CD | EKS / kubectl | 11/20 EKS **워커 1.37.1 계열**, 강사 kubectl **1.36.2-eks**. 11/24 **1.37.2**는 kubeadm 실습 기록 | 팀 EKS 버전은 확인 대기. 우빈이 제어 영역·워커 버전을 전달하면 찬영이 같은 마이너의 kubectl을 기준으로 설치 |
| AWS · CI/CD | AWS Load Balancer Controller | 팀 Helm 차트 버전과 컨트롤러 이미지 태그 **확인 대기** | 우빈이 설치 후 차트 버전과 실제 이미지 태그를 각각 기록하고 찬영과 ALB 대상 그룹 상태 확인 |
| AWS · CI/CD | ECR / CPU | 서울 리전 `ap-northeast-2`, 이미지 플랫폼 **`linux/amd64`** 기준안. ECR에는 앱 이미지를 Git 커밋 SHA 태그로 등록할 계획 | 우빈이 워커의 `kubernetes.io/arch`를 확인하고 찬영이 같은 플랫폼으로 빌드. 배포 기록에 ECR 이미지 digest를 남김 |

**서비스 포트와 환경 변수**

| 연결 | 팀에서 맞출 값 |
| --- | --- |
| 사용자 → ALB → 공지 앱 | HTTPS **443** → Tomcat **8080** (`APP_PORT`). 11/24의 Service **80**·NodePort **31000**은 수업 구성. 팀 Service 포트와 헬스 체크 경로는 매니페스트 작성 시 확정 |
| Jenkins 관리 / 배포 SSH / DB | Jenkins UI **8080**, SSH **22** (`DEPLOY_PORT`), MariaDB **3306**. Jenkins와 Tomcat은 서로 다른 서비스 |
| 빌드·배포 설정 | `APP_DIR`, `APP_PORT`, `AWS_REGION`, `AWS_ACCOUNT_ID`, `ECR_REPO`, `EKS_CLUSTER`, `K8S_NAMESPACE`, `EKS_ASG`, `DEPLOY_HOST`, `DEPLOY_PORT` |
| 앱·검증·알림 연결 | 배포 예시의 이름은 `DB_HOST`, `CACHE_HOST`, `NOTICE_URL`, `GREEN_CHECK_URL`, `SNS_TOPIC_ARN`. 앱이 실제로 읽는 DB 인증 변수명은 서버 인계 때 확정. 실제 값은 저장소 밖에서 주입 |

**인계 순서** — 준호가 앱 커밋·POM·WAR 이름·조회 경로를 전달하면 찬영이 첫 Jenkins 빌드에서 확인한다. 우빈은 RDS 엔진, EKS 버전·CPU, 컨트롤러 버전을 전달한다. [앱 인계표](app/README.md) · [Jenkins 빌드 기준](cicd/jenkins/README.md) · [배포 환경 변수 예시](cicd/config/deploy.env.example)

수업 근거는 10/30 Java 3-Tier·RDS, 11/16 Jenkins·Maven, 11/18 Docker·JDBC, 11/20 EKS, 11/24 Kubernetes CI/CD 실습 일지다.

## 요구사항과 인수 기준

| ID | 요구사항 | 주 담당 / 협업 | 인수 기준 |
| --- | --- | --- | --- |
| SRS-REQ-01 | 본사·지사 VLAN, 라우팅·게이트웨이 이중화, 방화벽 ACL·NAT·IPsec VPN | 강민서 | 업무망의 관리 포트 접근 차단, 관리망 허용, 회선·장비 장애 후 경로 전환과 통신 복구를 기록한다. |
| SRS-REQ-02 | 두 AZ의 EKS, HTTPS ALB와 전환·복귀, RDS·S3 이관 | 이우빈 / 이준호·강찬영 | 버전별 응답, 워커 교체 시간, 이관 전후 건수·해시와 원본 저장소 외부 직접 접근 차단을 확인한다. |
| SRS-REQ-03 | Git 변경으로 테스트·빌드·ECR 등록, 후보 배포·검증·자동 복귀 | 강찬영 / 이우빈 | 커밋·빌드 로그·이미지 태그를 대조하고 배포 중 실패 수와 롤백 후 이전 버전 응답을 확인한다. |
| SRS-REQ-04 | 격리 실습망 보안 점검, 접근 통제와 보안 로그 검증 | 강민서 / 이준호 | 개선 전후 점검 결과와 비인가 접근 차단 기록을 방화벽·IDS 로그와 대조한다. |
| SRS-REQ-05 | 계정·SSH·로그·백업 정비, 원본 목록과 운영 메일 수신 체계 | 이준호 / 강민서·이우빈·강찬영 | 원본 백업과 이관 대조표, Snort·백업·CloudWatch·Jenkins 알림의 메일 수신 기록을 확보한다. |

<details>
<summary><b>비기능 요구사항 NFR-01 – 07</b></summary>

| ID | 항목 | 검증 기준 | 담당 |
| --- | --- | --- | --- |
| NFR-01 | 가용성 | 워커 한 대 중단 중 공지 조회 유지 여부와 ASG의 교체 시간을 측정한다. | 이우빈 |
| NFR-02 | 무중단 배포 | 배포 중 조회 실패 0건을 목표로 삼고 전환 후 검사 실패 시 자동 복귀를 확인한다. | 강찬영 |
| NFR-03 | 데이터 무결성 | 이관 전후 게시글 건수·대표 본문·파일 해시가 모두 일치한 뒤 서비스 주소를 전환한다. | 이준호·이우빈 |
| NFR-04 | 보안 | ACL·보안 그룹·IAM은 최소 권한을 적용하고 관리 접속은 Bastion과 SSH 키 인증을 사용한다. | 강민서·이우빈·이준호 |
| NFR-05 | 성능 | 첨부 다운로드 부하 중 공지 응답을 확인하고 캐시를 거치지 않는 경로를 따로 측정한다. | 이우빈 |
| NFR-06 | 운영성 | 보안·백업·장애·배포 알림을 한 메일함에서 확인하고 운영팀에 대응 절차를 인계한다. | 이준호 |
| NFR-07 | 비용 | 예상 비용과 실제 비용을 비교하고 블루·그린 동시 운영 시간과 워커 용량을 기록한다. | 이우빈·강찬영 |

</details>

최종 이관 전에는 글 등록과 파일 업로드를 잠시 멈추고 원본을 대조한다. 건수·본문·해시가 맞으면 주소를 전환한다. [제약사항과 요구사항 원문](docs/requirements/README.md)

## 최종 시연

| 시나리오 | 확인할 결과 |
| --- | --- |
| **원본을 보존했는가?** | 이관 전후 게시글 건수·대표 본문과 첨부파일 SHA-256이 일치한다. |
| **배포 중에도 공지를 읽을 수 있는가?** | 운영 주소를 연속 조회하며 Blue → Green 전환 전후의 응답 버전과 총 요청 수를 기록한다. 목표는 조회 실패 **0건**이다. |
| **새 버전에 오류가 생기면 어떻게 되는가?** | 전환 전 검사에 실패하면 Blue를 유지한다. 전환 후 검사에 실패하면 Blue로 자동 복귀하고 이전 버전이 다시 응답하기까지의 시간을 잰다. |
| **워커 한 대가 멈추면 어떤 영향이 있는가?** | 사용자 요청의 실패·회복 시각과 ASG 대체 워커의 준비 시각을 각각 기록한다. |

[시연 측정값 기록표](docs/delivery/README.md)　·　[고객 시나리오 원본 화면](docs/images/scenario.png)　·　[제공 자료 전체 목록](docs/originals/README.md)

## 저장소 구조

```text
Final_4gl_team_smoke/
├─ network/        강민서 · topology · policies · verification
├─ server/         이준호 · configuration · backup · mail
├─ aws/            이우빈 · infrastructure · migration · operations
├─ cicd/           강찬영 · jenkins · docker · kubernetes · ansible · verification
├─ app/            공지 웹앱 소스와 인계표
├─ docs/
│  ├─ templates/   파트별 기록 양식·출발점 코드 (점수 집계 제외)
│  ├─ daily/       일일 기록 MMDD.md
│  ├─ presentation/ 발표 자료 후보 색인 (가린 캡처 + 슬라이드 설명)
│  ├─ delivery/    일정 · 인계 · 결과 기록표
│  ├─ progress/    진행률 기준 · evidence.json
│  ├─ architecture/ requirements/ originals/ demo/
│  └─ images/live/ Actions가 그리는 README 패널
├─ AGENTS.md      AI 도구·팀원 공통 작업 규칙 (CLAUDE.md가 참조)
├─ SECURITY.md    민감값 노출 대응 · 자동 검사
├─ tools/
│  ├─ progress/report.py   이정표 점수 집계
│  └─ readme/build.py      README 라이브 패널 생성
└─ .github/        이슈 폼 4종 · PR 양식 · 라벨 · 워크플로 (진행률·비밀 스캔·PR 검사)
```
