# 일정과 통합 검증

[프로젝트 홈](../../README.md) · [요구사항 ID와 담당자](../requirements/README.md)

## 첫날 작업표

**11월 26일(목)** · 첫날의 공동 목표는 공지 앱과 서버 정보를 주고받고, GitHub에 올린 변경으로 Jenkins가 WAR를 한 번 만드는 것이다.

| 담당자 | 먼저 할 일 | 다음 사람이 확인할 결과 |
| --- | --- | --- |
| [강민서 · 네트워크](../../network/README.md#작업-체크리스트) | 본사·지사의 VLAN, 서버 위치, 허용할 통신 방향을 한 장에 표시 | 이준호가 Bastion·웹·메일 서버의 위치와 허용 경로를 확인 |
| [이준호 · 서버](../../server/README.md#작업-체크리스트) | 기존 공지 앱의 소스 위치, Java·Tomcat 버전, WAR 이름, 공지 조회 경로를 공유 | 강찬영이 같은 소스를 받아 빌드하고 조회 경로를 확인 |
| [이우빈 · AWS](../../aws/README.md#작업-체크리스트) | 실습 예산·가동 시간과 Jenkins EC2 접속 경로, Webhook 수신 경로를 합의 | 강찬영이 EC2에 접속하고 GitHub에서 Jenkins까지 연결 가능한지 확인 |
| [강찬영 · CI/CD](../../cicd/README.md#작업-체크리스트) | Jenkins 수동 빌드 성공 후 Webhook 연결. 테스트 커밋 한 번 push | 같은 커밋 SHA가 Jenkins 로그에 보이고 테스트 결과와 WAR가 남음 |

## 파트 간 인계

| 시점 | 주는 사람 → 받는 사람 | 함께 대조할 항목 |
| --- | --- | --- |
| 첫 빌드 | 이준호 → 강찬영 | [앱 인계표](../../app/README.md)의 소스·버전·조회 경로 |
| 이관 직전 | 이준호 → 이우빈 | 원본 백업 시각, 게시글 건수·대표 본문, 첨부파일 SHA-256 목록 |
| 후보 배포 | 이우빈 ↔ 강찬영 | ECR 위치, EKS 네임스페이스, Blue·Green 대상 그룹, Green 검사 경로, 전환·복귀 스크립트 |
| 알림 통합 | 강민서·이우빈·강찬영 → 이준호 | 같은 테스트 건의 발생 시각·식별자와 운영 메일함 수신 기록 |

연동이 막히면 [작업 이슈](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/new?template=team-task.yml)에 필요한 값과 완료 기준을 적고, 해결한 설정·로그 링크를 같은 이슈에 남긴다.

## 수행계획서 일정 · 2026년

| 기간 | 작업 | 담당 |
| --- | --- | --- |
| 11/21–11/26 | SRS·RFP 검토, 통합 아키텍처와 파트 간 연결 지점 검토 | 이준호 주관 · 전원 |
| 11/26–12/03 | 본사·지사 네트워크 구축과 격리망 보안 통제 검증 | 강민서 |
| 11/26–12/03 | Linux·메일 서버 정비와 이관 원본 준비 | 이준호 |
| 11/26–12/05 | AWS·EKS 및 데이터 이관 기반 구축 | 이우빈 |
| 11/26–12/05 | CI/CD와 후보 검증·트래픽 전환 연동 | 강찬영 |
| 11/30–12/07 | 통합 테스트와 장애 조치 검증 | 강찬영 주관 · 각 파트 |
| 12/07–12/09 | 최종 보고서와 발표 자료 | 이준호 주관 · 강찬영 시연 협업 |

## 결과 기록표

구축 후 측정값과 로그 또는 PR 링크를 채운다. 각 행에 실제 확인 범위와 아직 계획 단계인 부분을 구분한다.

| 시험 | 남길 증거 | 결과 |
| --- | --- | --- |
| 데이터 이관 | 원본·대상 게시글 건수, 대표 본문, 파일별 해시 | 11/27 AWS 개별 저장소 검증: RDS14/1/6·비교 digest, EFS 두 AZ·S3 첨부 SHA가 원본과 일치. [실제 명령·대조 범위](../../aws/migration/1127-source-and-target-evidence.md). 최종 업무 앱 통합·서비스 주소 전환은 별도 대기 |
| 정상 배포 | 커밋 SHA, Jenkins 빌드 번호, ECR 태그, 전환 전후 버전, 총 요청·실패 수 | 정적 CD #4 Green v3→v4, Blue v2 유지(50초). 최종 JSP CI #8 ECR 검증 및 Green patch까지. 실제 업무 앱 정상 배포/승인 전환은 대기. [로그](../../cicd/verification/1127-day2-afternoon.log) |
| 전환 전 차단 | Green 검사 실패 로그, 운영 주소의 Blue 응답 유지 | 측정 전 |
| 전환 후 자동 롤백 | 전환 시각, 실패 판정, 복귀 시각, 복귀 버전, 연속 조회 결과 | 정적 Release #4 22.98/21.64초, #5 20.23/21.56초(전환/복귀 확인), 341/341 PASS·실패0. 합성 검사 실패, CSV 원본 대기, 실제 업무 롤백·RTO 별도. [집계](../../cicd/verification/1127-alb-continuity-summary.md) |
| 워커 장애 | 사용자 요청 실패·회복 시각과 ASG 대체 워커 준비 시각 | 측정 전 |
| 접근 통제·운영 알림 | 허용·차단 로그, Snort·백업·장애·배포 메일 수신 시각 | 온프레미스 root 차단·중앙 로그, 문의 12:50·백업 성공 16:20 수신. Snort/CloudWatch/Jenkins 및 최종 방화벽 통합 대기. [서버 검증](../../server/verification/1127-ops-check.md) |
| 비용 | 예산 대비 실제 비용, Blue·Green 중복 시간과 워커 용량 | 측정 전 |

## 11/30 DAY3 오전 추가 결과 (위 DAY2 기록 보존)

- 실제 JSP 자동 CI #18 및 ECR 성공, Green 후보 실제 RDS/EFS/교차 Pod CRUD 성공 기록. [CI 원본 발췌](../../cicd/verification/1130-notice-ci-build-18-auto.log) · [Green 결과](../../cicd/verification/1130-green-functional-check.md). 정상 업무 전환/복귀 및 신규 첨부는 미확인.
- AWS 인계: 예약 동기화 24초 및 CloudFront/OAC 성공 보고, CronJob 현재 정지, 서비스 HTTPS 대기. Slack 연결/코드 병합 완료, 실제 배포 수신 미확인.
- [DAY3 일일 기록](../daily/1130.md). 기존 정적 341/341·20.23/21.56초 결과를 실제 JSP 실측으로 변경하지 않는다.

## 11/30 12:43 실제 업무 앱 전환 및 복귀 실측

[검증 근거](../../cicd/verification/1130-jsp-live-rollback.md): 12:43 실제 JSP Jenkins ROLLBACK_TEST SUCCESS: Green→Blue 21.69초, 합성 실패→Green 자동 복귀 23.93초, HTTP 262/262(실패0), CSV·로그 아카이브, Slack 발송 성공. CICD4 실행 근거 등록. 전체 Git→CI→DEPLOY_SWITCH 자동 호출 및 신규 후보 배포 실측은 별도; 워커 장애·HTTPS·테스트 데이터 정리 미확인.

## 11/30 12:58 전체 자동 연쇄 성공

[실측 근거](../../cicd/verification/1130-full-cicd-auto-release.md): 12:58 실제 자동 연쇄 SUCCESS: SCM→CI #25→JSP release, Blue 신규 1bf8322 patch·Ready2/Healthy2·기능 PASS, Green→Blue 전환 21.97초, HTTP 148/148·실패0, CSV/로그 아카이브, Slack 발송 성공. 하위 잡 약 6분57초(상위 CI 제외). 이전 합성 롤백 262/262와 별도 실측. 상위 #25 콘솔/해시 세부 및 워커 장애·HTTPS·시험 데이터 정리 별도.


## 11/30 DAY3 AWS 후속 검증·인계

위 표와 오전 기록은 당시 관찰 이력이며, AWS 최신 결과는 아래를 따른다. [DAY3 근거 색인](../../aws/verification/1130-day3-evidence.md) · [일일 기록](../daily/1130.md).

| 항목 | 실제 확인 결과 | 남은 인계 |
| --- | --- | --- |
| 첨부 배포 | 신규 파일 예약 동기화24초·해시 일치, S3직접403/CloudFront200·캐시Hit | 시험 후 CronJob 정지, FILE_BASE_URL·서비스 HTTPS 별도 |
| 복구 | PITR 시험DB Available12분35초·TLS·복원DB15/2/6, S3버전복구PASS | 서비스 전체RTO·운영DB전체대조와 구분 |
| AWS 알림 | 15:04 강제ALARM/OK SNS action 및 기존 서버 Slack 수신 화면 대조 | 실제 장애임계치·Budgets수신 미확인. 공용설계 차이 [#45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45) |
| 비용 | 월$20 예산3조건, CE11/25~30 표시$34.15 | Budgets$0과 기간·필터·비용기준 대조 필요. 원인 미확정 |
| 가용성·권한 | 두AZ Ready, ASG Healthy2, Ansible 임시exec회수 결과 | 워커중단·대체준비시간, PDB 및 개인IAM임시정책/AdministratorAccess 정리 [#11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11) |

새 캡처9장과 상세 명령·출처를 추가했으며, 팀원 Redis·CI/CD·Slack 결과는 기존 문서에 연결한다. 원문 없는 설정·스크립트를 복원해 실행 코드로 게시하지 않았다.

## 12/01 DAY4 AWS 검증 보완

[실제 워커 교체·HTTPS·Descheduler](../../aws/operations/1201-https-worker-descheduler.md): 계획 drain 후 ASG 교체 유도, 신규 Ready 12:39:10·기존 제거 관측12:40:07, 294/294 HTTPS200(12:37:20~12:39:57), 최종 ASG Healthy2. [팀 HTTPS VERIFY](../../cicd/verification/1201-https-handoff.md)는 443 읽기 전용 검증 성공이며 신규 전환/복귀는 미실행.

후속 화면 대조: 시작 마커 12:38:32 기준 신규 Ready 38초, 기존 제거 95초. HTTPS 연속 표본은 12:39:57 종료이며 최종 12:47 정상 확인은 별도.

### 12/01 AWS 실제 원본·캡처 보완

[출처·시각 색인](../../aws/verification/1201-source-index.md) · [HTTPS·권한](../../aws/infrastructure/1201-https-and-rbac.md) · [워커·Descheduler 상세](../../aws/operations/1201-worker-and-descheduler.md). 기존 CSV·Green/PDB를 재사용하고 실제 캡처 14장·Blue 시험 values·초기 dry-run/오전 오류를 보완했다. 최종 각 슬롯 2/2·2AZ·PDB 각 1, Forbid/5분/AsiaSeoul/suspend False/dry-run False, 조회된 성공 Job 06:00·06:05·06:15 UTC 각 0 eviction 확인. 워커 교체부터 예약 재분산까지 한 번의 전체 연쇄 시험은 아니다.

HTTPS 현재 경로의 실제 전환/롤백, 실제 Ansible 주체 권한, CI/CD 공유 lock·suspend 복원은 [인계 #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)에서 이어간다. 공식 AWS 7/8(87.5%) 유지, 타 파트 점수·기준 변경 없음.

## 12/02 DAY5 AWS 후속 검증·인계

[권한·HTTPS공동검증](../../aws/infrastructure/1202-permissions-and-release.md) · [성능/CPU/DB](../../aws/operations/1202-performance-and-cpu.md) · [비용·예산경보](../../aws/operations/1202-cost-monitoring.md) · [스토리지·백업](../../aws/operations/1202-storage-and-recovery.md) · [원본색인](../../aws/verification/1202-source-index.md).

| 항목 | 실제 후속 결과 | 남은 인계 |
| --- | --- | --- |
| 권한·HTTPS | 실제Ansible7yes/3no·IAM 443 allowed/80 implicitDeny, RequestedRegion 제공·MissingContextValues=[]. 팀HTTPS전환·복귀698/698, guard정상복원 | 개인임시권한회수·최종RBAC/values·강제종료복원 [#11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11) |
| 성능 | AWS461지표/SQL한도30/CPU333초, 팀최종1000/1500VU PASS·2000VU응답미수신636FAIL | 단일원인미확정, NFR-05첨부/캐시우회·장기부하 별도 |
| 알림·비용 | Lambda수동리포트·Budgets ACTUAL80% Slack수신. 문의#13수신은 서버PR67 | Scheduler 실제 자동실행·v3 배포본 동일성·지원 요금 처리, 공용알림설계 [#45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45) |
| 첨부·백업 | EFS공유파일SHA·Job23초·S3직접403/CloudFront200·동일SHA·시험prefix정리. RDS백업1일·snapshot3개 | 정기동기화중지·RedisHA비활성은운영합의필요. 당일복원성공주장없음 |

AWS2에현재HTTPS실제전환/복귀근거등록, AWS8/8판정. 타파트기록·산식보존. 위DAY2~DAY4의미확인표현은당시이력이며이후결과는이날짜항목에누적한다.
