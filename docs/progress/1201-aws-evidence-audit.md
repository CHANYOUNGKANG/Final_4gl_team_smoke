# 2026-12-01 DAY4 — AWS 진행률 근거 재판정

[기존 산정 기준](README.md) · [근거 등록](evidence.json) · [AWS 상세 작업일지](../../aws/WORKLOG.md) · [DAY3 판정 이력](1130-aws-evidence-audit.md) · [원본 수집 색인](../../aws/verification/1201-source-index.md)

## 판정 기준과 변경 범위

저장소의 기존 **구현 근거 1점 + 이정표 완료 조건에 맞는 실행 근거 1점**을 적용한다. 계산 코드와 다른 파트의 등록 근거는 수정하지 않는다. 작업 전 main `0a43b17`의 실제 계산 대상 154개 파일을 원격 Git blob SHA와 대조하고 원래 `report.py`를 실행한 값은 **AWS 6/8(75%), 팀 22/32(68.8%)**였다.

검토 중 [PR #53](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/53)과 [PR #54](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/54)가 main에 반영됐다. 이후 main `b9d56da`의 기존 근거 등록은 **AWS 7/8(87.5%)**다. 이번 추가 감사도 그 점수를 유지하며, 실제 첨부에서 회수한 명령·시계열·실패 경과와 판정 범위를 보완한다. 사용자 요청, 예상 점수 또는 팀원에게 전달된 숫자만으로 점수를 올리지 않는다.

| 이정표 | DAY3 | DAY4 판정 | 근거와 범위 |
| --- | ---: | ---: | --- |
| AWS1 두 AZ EKS | 2 | 2 | 기존 구성·실행 근거 유지. 대체 후 노드 2개가 각각 2a/2c에서 Ready인 당일 관찰 추가 |
| AWS2 HTTPS와 전환·복귀 | 1 | **1 유지** | 12/1 서비스 도메인·ACM·TLS 및 HTTP 301/HTTPS 200은 실제 확인. 11/30 전환·복귀는 HTTP 경로의 과거 성공이다. 현재 HTTPS 443 경로의 전환·복귀 실행은 미확인으로 verification을 등록하지 않음 |
| AWS3 데이터 이관 | 2 | 2 | 기존 원본/대상 건수·digest·파일 SHA 대조 유지. 12/1 작업으로 과거 이관을 중복 계산하지 않음 |
| AWS4 워커 교체·장애 관찰 | 1 | 2 | 사전에 앱이 비워지고 스케줄링이 비활성화된 워커의 ASG Unhealthy 유도 교체. 신규 Ready 관측 38초, 대상 NotReady 구간 포함 HTTPS 294/294, 기존 노드 목록 제외 관측 95초. 급작스러운 활성 앱 워커 손실 시험과 구분 |
| **AWS 합계** | **6/8(75%)** | **7/8(87.5%)** | 대표 4개 구축 이정표에 대한 판정. HTTPS 전환·복귀 실행 검증 1점이 남음 |

최신 main `b9d56da`의 점수 계산 대상 156개 파일을 원격 Git blob SHA와 대조한 뒤 변경하지 않은 `report.py`로 재계산했다. main과 이번 문서 보완본 모두 **AWS 7/8(87.5%), 팀 23/32(71.9%)**이며, 다른 파트의 근거 등록은 그대로다. 실제 최신 main의 공식 집계는 [Issue #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)과 [진행률 Actions](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/actions/workflows/project-progress.yml)에서 확인한다. 이 추가 감사는 이미 등록된 AWS4에 중복 점수를 부여하지 않는다.

## AWS2 — HTTPS 구현 성공과 현재 경로의 전환 검증을 구분

DAY3 감사는 ALB 서비스 도메인·ACM·HTTPS 및 TLS 접속 근거를 확보한 뒤 기존 실제 전환·복귀 결과와 함께 판단하도록 남겼다. 이는 HTTPS 접속만 확인되면 verification을 자동 등록한다는 기준이 아니다. 기존 [진행률 규칙](README.md)은 **이정표 전체 인수 조건에 맞는 실행 결과**를 요구하며, [SRS-REQ-02](../requirements/README.md)는 **HTTPS ALB와 전환·복귀, 버전별 응답**을 연결해 확인한다.

- **12/1 AWS 자료:** [HTTPS·접근 통제 상세](../../aws/infrastructure/1201-https-and-rbac.md)의 서비스 도메인, 서울 ACM ISSUED, ALB HTTPS와 HTTP 80→443 301, TLS 접속 확인을 구현 근거로 보존한다. CloudFront HTTPS를 ALB 성공의 대체 근거로 쓰지 않는다.
- **12/1 팀원 독립 확인:** [CI/CD HTTPS 인계 기록](../../cicd/verification/1201-https-handoff.md)의 15:21 DNS·HTTP 301·HTTPS 200·health/version·공지 목록, 15:26 Ansible VERIFY, 15:42 Jenkins VERIFY 결과다. Blue 100/Green 0와 양 슬롯 Ready 2/Healthy 2를 확인했지만, VERIFY는 라우팅·Deployment를 바꾸지 않는다.
- **11/30 실제 HTTP 전환·복귀:** [JSP 롤백 실측](../../cicd/verification/1130-jsp-live-rollback.md)과 [전체 자동 연쇄](../../cicd/verification/1130-full-cicd-auto-release.md)는 유효한 과거 공동 실행 근거로 유지한다. 현재 HTTP 80이 redirect이고 HTTPS 443이 트래픽을 forward하는 구성에서, 이전 HTTP listener의 실행 결과를 현재 HTTPS listener의 실제 전환 결과로 바꾸어 부르지 않는다.
- **현재 미확인:** HTTPS 443 listener에서의 실제 전환·이전 버전 복귀, 변경 전후 버전 응답과 연속 요청 결과가 남아 있다. 권한 시뮬레이션의 Allowed는 해당 Ansible 역할의 실제 `ModifyListener` 호출·전환 성공을 대신하지 않는다. Descheduler와 배포의 동시 실행 통제도 별도 후속 작업이다.

따라서 AWS2는 **implementation 1점, verification 미등록**을 유지한다. 기능이 전혀 없어서 0점인 상태가 아니라, 현재 HTTPS 경로의 전체 실행 검증 1점이 남은 상태다. 계산 코드나 완료 기준을 바꾸지 않고 실제 실행 근거가 확보될 때 재판정한다.

## AWS4 — 실제 원문을 같은 시간축으로 대조

근거는 사용자 첨부 `붙여넣은 텍스트(2).txt`의 [HTTPS CSV](../../aws/verification/1201-worker-https.csv), `붙여넣은 텍스트(1)(8).txt`의 [노드 조회 기록](../../aws/verification/1201-worker-nodes.log), `image(10).webp`의 [ASG 명령·기준 시각 캡처](../../aws/evidence/1201-asg-replacement-request-masked.png)다. [워커·Descheduler 상세 과정](../../aws/operations/1201-worker-and-descheduler.md)과 [원본 수집 색인](../../aws/verification/1201-source-index.md)에 출처를 연결한다. 실제 노드·인스턴스·관리 주소는 공개본에서 치환한다.

| 시각 KST — 모두12/1 | 실제 관찰 | 해석 |
| --- | --- | --- |
| 12:37:20 | HTTPS 요청 기록 시작 | `/health`, `/notices`를 반복 조회 |
| 시험 전·12:37:41 첫 노드 조회 | 대상노드는 `Ready,SchedulingDisabled`, 별도 Pod 조회에는 DaemonSet4개만 존재 | 앱이 대상노드에 없고 다른 워커에서 실행 중인 시험 조건. 갑작스러운 활성 앱 노드 손실로 표현하지 않음 |
| 12:38:32 | 명령 직전 `START_TIME` 출력. 이어 ASG `set-instance-health ... Unhealthy`와 “ASG REPLACEMENT REQUEST ACCEPTED” 출력 | 교체 요청 직전 기준 마커. API 요청 수락 자체의 시각을 측정한 것은 아님 |
| 12:38:59 / 12:39:05 | 신규노드 `NotReady` | 신규 노드 등록 후 준비 중 |
| 12:39:10 | 신규노드 첫 `Ready` 조회 | 시작 마커 기준 **38초**. 약 5초 주기 조회의 최초 관측값 |
| 12:39:44 | 기존 대상노드 첫 `NotReady,SchedulingDisabled` 조회 | 실제 NotReady 상태가 연속 요청 표본과 겹침 |
| 12:39:57 | HTTPS 요청 기록 종료 | 전체294건 모두200. NotReady 최초조회부터 이때까지26건 모두200 |
| 12:40:07 | 기존노드가 조회 목록에서 처음 제외 | 시작 마커 기준 **95초**. 정확한 EC2 종료 시각을 직접 측정한 것은 아님 |
| 12:40:13 및 후속 조회 | 노드2개Ready, AZ2a/2c | 대체 후 노드 용량 복구 확인. 앱Pod4개는 기존 다른 한 워커에 남은 상태 |

### CSV를 실제로 재집계한 값

- 표본 기간: **12:37:20–12:39:57 KST**.
- 전체 **294건 = /health147건 + /notices147건**.
- HTTP200 **294건**, 비200 **0건**.
- 기존 대상노드의 첫NotReady 조회 **12:39:44**부터 마지막 요청 **12:39:57**까지 기록된 **26건(/health13, /notices13)도 모두200**이다.
- 원본 마지막 집계 `TOTAL=294 SUCCESS=294 FAILURE=0`와 실제 CSV행을 대조했다.
- CSV는 HTTP응답코드 표본이다. 모든 응답본문·DB질의·부하 수준을 함께 검증했다는 뜻은 아니다.

### 기존 기준을 충족한다고 판정한 이유

현재 [NFR-01](../requirements/README.md)은 **워커 한 대 중단 중 공지 조회 유지 여부와 ASG 교체 시간**을 요구한다. 원문에서는 ASG에 대체를 요청한 기록, 새 워커의Ready, 기존 대상의NotReady, 그 NotReady 구간의 실제 `/notices` HTTP200이 같은 시간축에서 확인된다. 따라서 현재 저장소 이정표에 대한 실행 근거로 등록한다.

기준에 **“사전 드레인 금지”**, **“앱이 실행 중인 워커의 예고 없는 중단만 인정”**이라는 조건은 없다. 이를 새 필수 조건으로 만들어 기존 시험을 미수행으로 처리하지 않는다. 동시에 이번 시험 조건을 숨기거나 갑작스러운 노드 장애·AZ 장애·모든 상황의 무중단 보장으로 확대하지 않는다.

### 남는 한계와 후속 시험

- 대상노드에는 시험 전에 앱Pod가 없었다. 신규노드Ready가 기존노드NotReady보다 먼저 관측됐다. 이번 결과는 **사전 정리된 워커의 통제된 ASG 대체** 범위다.
- 요청 기록은 기존노드가 목록에서 제외된 최초 관측보다 **10초 먼저 종료**됐다. **목록 제외 이후의 연속 요청 결과는 이 CSV에 없다.** 다만 종료 전 실제NotReady구간의26건은 확인된다.
- 새 워커 Ready 38초와 기존 노드 목록 제외 95초는 명령 직전 시작 마커에서 서로 다른 사건의 최초 관측까지 걸린 시간이다. 둘을 사용자 장애 시간·서비스 RTO로 부르지 않는다. 실패가 관측되지 않은 표본에서 장애 지속시간을 임의 산출하지 않는다.
- 대체 직후 앱 4개가 기존 한 워커에 남았다는 문제와, 뒤이은 Descheduler/PDB 재분산 결과는 별도 작업이다. [수동 eviction 원문](../../aws/verification/1201-descheduler-excerpts.log)과 [최종 두 AZ 분산·PDB·HTTPS 화면](../../aws/evidence/1201-final-topology-pdb-https-masked.png)을 함께 연결한다. 노드 Ready 시점이 앱의 두 AZ 재분산 완료 시점은 아니다.
- 향후 활성 앱 워커의 비계획 손실, 삭제 뒤 충분한 관찰 구간, 추가 부하·AZ 장애 시나리오는 운영 검증을 넓히는 후속 시험이다. 기존 NFR-01에 명시되지 않은 검증을 이미 수행했다고 쓰지 않는다.

## 전체 프로젝트의 남은 범위

AWS2의 남은 실행 검증 외에도 Descheduler/배포 간 충돌 방지, 비용 경보 수신과 예산·실제 비용 대조, Redis 운영 적용·정식 성능 비교, 개인 임시 IAM 권한 회수·최소 권한, `FILE_BASE_URL` 앱 연동 등은 최신 근거에 따라 계속 추적한다. 7/8은 대표 이정표의 구축 지표이며 전체 요구사항 검수나 남은 작업 시간 비율이 아니다. 공용 요구사항·다른 파트 점수는 이 감사에서 변경하지 않는다.

[인프라·앱·권한 인계 Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11) · [알림 설계 합의 Issue #45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45)
