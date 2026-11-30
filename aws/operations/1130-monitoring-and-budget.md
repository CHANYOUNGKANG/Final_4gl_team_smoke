# DAY3 운영·복구·비용·권한 검증 (2026-11-30)

[공통 요구사항](../../docs/requirements/README.md) · [실제 화면의 마스킹 전사](../verification/1130-observed-results.log) · [DAY2](1127-sync-and-handoff.md)

## CloudWatch → SNS
서울 리전, 운영 점검용 EC2와 CloudShell의 사용자 화면에서 확인. 대시보드 `smoke-monitoring`은 ALB 대상 수/5xx/요청/응답 시간, ASG 용량, 워커 CPU, RDS CPU/저장공간/연결과 경보 상태를 관찰한다. 5xx 그래프 데이터 없음은 실패 0을 입증하지 않는다.
14:32경 사용자 CLI 회수: 경보 7개 OK, Enabled=true, AlarmActions/OKActions 빈 배열. SNS 및 Amazon Q 연동을 확인한 뒤, CloudShell에서 실제 경보 7개에 연결 완료 출력. 기존 설정을 describe-alarms로 백업하고 put-metric-alarm --generate-cli-skeleton input의 허용 키만 jq로 남긴 다음 기존 AlarmActions/OKActions에 SNS를 중복 없이 추가하여 put-metric-alarm으로 저장했다. 실제 전체 스크립트 원문 파일은 미확보.
- 경보: smoke-alb-5xx, smoke-asg-capacity-low, smoke-blue-healthy-low, smoke-green-healthy-low, smoke-rds-cpu-high, smoke-rds-storage-low, smoke-target-5xx.
- 읽기 점검 명령: `aws cloudwatch describe-alarms --region ap-northeast-2 --alarm-name-prefix smoke- --query 'MetricAlarms[].{Name:AlarmName,State:StateValue,Enabled:ActionsEnabled,AlarmActions:AlarmActions,OKActions:OKActions}' --output json` (실제 ARN은 공개 금지).
- 합성 시험: `aws cloudwatch set-alarm-state --region ap-northeast-2 --alarm-name smoke-alb-5xx --state-value ALARM --state-reason "SMOKE test"` 후 OK로 복귀 (reason은 공개용 예시). `aws cloudwatch describe-alarm-history --region ap-northeast-2 --alarm-name smoke-alb-5xx --history-item-type Action --max-items 5`.
- 15:04:32 KST OK→ALARM, 15:04:47 ALARM→OK. SNS action 성공 두 건. 17:14 최종 조회 경보 7개 OK. Slack 실제 CloudWatch 두 메시지/온프레미스 SQS 및 메일 수신 별도. [Issue #29](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/29).

## 월 비용 예산
AWS Budgets 콘솔 16:12~16:13 업로드 화면: 월 $20, 2026-11-01 시작, 종료일 없음. 실제 >80%($16), 예상 >100%($20), 실제 >100%($20). 세 경보 미초과, 자동 작업 없음. 입력 단계에서 SNS ARN 사용을 관찰했으나 최종 구독자 ARN 전체와 실제 알림 수신은 별도 확인. 예산은 과금 차단이 아니다. MTD $0 표시와 실제 리소스 비용/크레딧 차감은 구분한다. Cost Explorer 및 청구 자료로 예상 대비 실제 비용을 추가 비교해야 한다.

## 워커/ASG·보안
17:14 KST 조회: 두 AZ 워커 2 Ready, Blue/Green 각각 2/2, 각 슬롯 두 AZ 분산. ASG min2/max3/desired2, 2 InService Healthy. PDB 조회 결과 없음. 경보 7개 OK. 이는 장애 전 기준 상태/관찰 기반 구축이며 노드 강제 중단·ASG 교체 소요 시간·HTTP 연속 측정은 확보하지 못했다. NFR-01 시험 전 팀 배포·롤백 작업과 충돌 방지, PDB 정책 합의, 실제 새 노드 ID 및 Ready 시각을 비공개 기록한 뒤 치환하여 게시한다.
Ansible 실제 `kubectl auth can-i` 결과: notice deployment patch와 지정 PVC get 허용, Secret 읽기·kube-system pods list·nodes delete 거부. 별도 관리 역할은 최소 권한 재검토 필요(상세 보안 정보 비공개). 관리 SG 화면은 승인된 단일 /32 출발지로 SSH 및 Jenkins 관리 접근 제한 확인; 실제 주소와 관리 연결 상세는 공개하지 않는다. IAM 사용자 위임 요청은 09:46 USER, 생성 완료 근거는 미회수. 15:18 Redis 일회성 시험용 exec RBAC 화면 확인, 후속 회수는 CI/CD 팀 보고 참조. 임시 권한 회수 및 설정 코드/실제 drift 대조 필요.

## Redis 인계
17:03~17:05 화면에서 ElastiCache Redis OSS 7.1.0, cache.t3.micro, 1 primary Available, cluster mode off, Multi-AZ/auto failover off, 저장 암호화 및 전송 TLS required, data subnet group 확인. RDS 원본과 Cache-Aside / fallback은 앱 담당과 협업. [CI/CD Redis 기록](../../cicd/redis/README.md)은 TLS PONG/후속 후보 검증의 팀원 자료다. 팀원 CI/CD 최신 main 근거: Green Redis ON 100/100 HIT(평균 15.61ms, P95 51.46ms), 격리 연결 오류 FALLBACK 4/4 HTTP200 및 별도 정상 HIT 4/4. Blue 운영 유지, Green ON 후보 유지. 정식 OFF/ON 비교·실제 Redis 전체 장애·운영 전환은 별도. [팀원 실측 및 기존 마스킹 캡처 9장](../../cicd/verification/1130-redis-live-candidate.md). 캐시 단일 노드를 HA로 발표하지 않으며 운영 HIT/fallback·정식 성능 측정 및 활성 전환은 별도. Secret/내부 주소는 저장하지 않는다.
