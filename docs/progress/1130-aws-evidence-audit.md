# 11/30 DAY3 AWS 진행률 근거

[기존 산정 기준](README.md) · [등록 파일](evidence.json) · [AWS 실제 자료](../../aws/verification/1130-day3-evidence.md) · [이전 DAY2 감사](1127-aws-evidence-audit.md)

## 판정

실제 구성·실행 자료를 확인한 뒤 기존 0/1/2점 기준을 적용한다. 계산 코드와 다른 팀원의 등록 근거는 바꾸지 않는다. PR #48은 AWS4의 실제 모니터링 부분 구현을 추가했고 이번 보완은 그 근거를 보강하는 것이며, 사용자 요청이나 어시스턴트의 “75% 예상”을 점수 근거로 사용하지 않는다.

| 이정표 | DAY2 | PR #48 이후·이번 보완 | 근거와 제한 |
| --- | ---: | ---: | --- |
| AWS1 두 AZ EKS | 2 | 2 | DAY2 검증 유지. DAY3 최신 노드 두 대 Ready·2a/2c, 양 슬롯 Deployment2/2 추가 관찰. 장애 교체는 별도 |
| AWS2 HTTPS·전환 | 1 | 1 | 실제 JSP 전환·복귀는 팀 DAY3 결과로 보완. ALB HTTPS·ACM·TLS는 미확인, CloudFront HTTPS를 대신 사용하지 않음 |
| AWS3 데이터 이관 | 2 | 2 | DAY2 실제 원본/대상 무결성 검증 유지. DAY3 예약 동기화, CloudFront 경로, PITR·S3 버전 복구는 추가 상태 기록 |
| AWS4 워커·모니터링 | 0 | 1 | ASG 지표·현재 Healthy2, 실제 CloudWatch 경보7개와11위젯, SNS 강제 상태 시험·Slack 수신. 워커 중단·요청 관찰·ASG 대체 시간은 없으므로 verification 미등록 |
| **AWS 합계** | **5/8 (62.5%)** | **6/8 (75.0%)** | 저장소의 구축 지표. 전체 요구사항 75% 또는 남은 작업 시간 25%를 뜻하지 않음 |

AWS4 implementation 근거는 [모니터링·비용·인계 기록](../../aws/operations/1130-monitoring-and-budget.md)과 연결된 실제 캡처다. 기존 partial implementation 규칙에 따라 PR #48에서 등록한 실제 모니터링 구성 1점을 유지한다. 이번 보완은 6/8→6/8이며 추가 점수를 만들지 않는다. 계산기는 implementation과 verification을 모두 넣으면 2점이 되므로 부분 알림 시험을 verification에 넣지 않는다.

## 전체 완료 조건과 남은 것

- AWS2: ALB 서비스 도메인·ACM·HTTPS 및 TLS 접속 근거를 확보한 뒤 기존 실제 전환·복귀 결과와 함께 판정한다.
- AWS4: NFR-01의 워커 한 대 중단 중 공지 요청 수·실패 수·회복 시각, ASG 대체 워커 준비 시간을 같은 시험 기록으로 남긴다. 현재 정상 인스턴스 두 대 또는 set-alarm-state 성공만으로 완료 처리하지 않는다.
- RDS PITR 12분35초는 Available 관측 구간이다. 서비스 전체 복구 시간으로 확대하지 않는다.
- 비용 예산 생성과 실제 알림 수신, 현재 정상 설정과 운영 장애 시험을 분리한다.

## 검증과 원격 반영

동일한 report.py와 실제 tracked 파일로 PR #48 이전 AWS5/8·팀21/32를 재현했다. PR #48 병합 후 main `32f5766`의 실제 README에서 AWS6/8·팀22/32를 확인했고, 이번 보완도 같은 점수를 유지하는지 동일 코드로 확인한다. 다른 파트의 등록과 파일은 보존한다. 브랜치 계산·푸시와 main 집계는 별개이며, 실제 main 값은 PR 병합 후 [Issue #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)·루트 README·라이브 패널·Actions를 다시 조회해 보고한다.

공용 알림 설계의 SNS→SQS→메일과 현재 Slack 통합의 차이는 기존 [Issue #45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45)에서 추적한다. 이번 변경으로 타인 점수나 공용 요구사항을 고치지 않는다.
