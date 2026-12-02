# 2026-12-02 DAY5 — AWS 운영 검증과 고부하 대응

> 이 문서는 예약 [PR #68](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/68)의 최초 수집 기록이다. 원문은 아래에 보존한다. 후속 검토에서 실제 Ansible/IAM·SQL·Budgets 수신·단발 Job/중지 CronJob의 캡처21장, CloudWatch 전체 표461행, Lambda 코드 아카이브를 추가 확보했다. 최신 결과는 [권한·HTTPS](../infrastructure/1202-permissions-and-release.md), [성능·CPU](1202-performance-and-cpu.md), [비용](1202-cost-monitoring.md), [스토리지](1202-storage-and-recovery.md), [자료 색인](../verification/1202-source-index.md)을 따른다. 아래 `미확보`·405행·새 이미지0장 등은 당시 수집 범위이며 새 실적이나 현재의 접근 제한으로 반복 사용하지 않는다.

담당 이우빈 · AWS. 팀원의 배포·부하 시험 및 앱 수정은 공동 결과로 명시한다. 이번 기록은 AWS에 직접 재접속하거나 인프라를 변경한 작업이 아니다.

## 실제 환경 및 목적

서울 ap-northeast-2, 두 AZ의 EKS 1.37, t3.medium 워커 2대, notice namespace의 Blue/Green 각 2개 Pod. 기존 ALB HTTPS, RDS MariaDB, EFS/S3/CloudFront, Redis OSS 7.1.0(cache.t3.micro, 단일 노드, Multi-AZ/자동 장애조치 비활성, 전송 암호화 필수)을 유지한다. CPU requests 250m/limits 500m, 메모리 512Mi/1Gi. [공용 설계](../../docs/architecture/README.md) · [통신 허용표](../../docs/architecture/ip-plan.md). VPN 제외는 당일 발표 범위에 대한 사용자 지시이며 공식 팀 산정 규칙은 변경하지 않는다.

## HTTPS 전환 및 복귀 (강찬영과 공동 검증)

AWS 443 경로의 기존 TLS/리스너 구성은 [DAY4](1201-https-worker-descheduler.md). 팀원의 [실행 보고서](../../cicd/verification/1202-final-release.md), 실제 실행 발췌와 CSV 3개를 대조하였다. 모의 단위시험의 0초 출력은 제외했다.

| KST 시험 | 전환 확인 | 자동 복귀 | HTTPS 표본 |
| --- | ---: | ---: | ---: |
| 09:50~09:52 기존 ROLLBACK_TEST | 22.52초 | 25.02초 | 270/270 |
| 10:22~10:24 Descheduler guard ROLLBACK_TEST | 23.38초 | 25.09초 | 274/274 |
| 10:48~10:56 DEPLOY_SWITCH | 23.55초 | 해당 없음 | 154/154 |

세 CSV의 모든 실제 표본 698개가 HTTP200/PASS이고 /health의 슬롯·버전 변화가 기록되었다. [기존 롤백 로그](../../cicd/verification/1202-https-rollback-excerpt.log) · [270 CSV](../../cicd/verification/1202-https-rollback-continuity.csv) · [guard 로그](../../cicd/verification/1202-guard-rollback-excerpt.log) · [274 CSV](../../cicd/verification/1202-guard-rollback-continuity.csv) · [신규 전환 로그](../../cicd/verification/1202-deploy-excerpt.log) · [154 CSV](../../cicd/verification/1202-deploy-continuity.csv). 롤백 원인은 합성 assertion failure이나 트래픽 변경은 실제였다. 698건은 세 시험의 측정 구간이며 전체 가동기간 SLA가 아니다.

실제 Ansible 주체의 RBAC 7/7 허용·3/3 제한 및 443 변경 성공은 팀 결과로 확인한다. PR #59의 공유 flock, 기존 suspend 보존, 진행 Job 대기, finally 복원으로 배포 중 eviction 충돌을 방지했다. 10:24:06/10:56:34 suspend=false 복원, 사후 PDB 각 minAvailable1. 강제 종료 복구 시험은 미실시. 80 IAM 거부와 서울 제한은 AWS 담당 보고이며 정책 원문 미확보. Secret은 값이 아닌 secretKeyRef만 검증했다. 문의 Slack 수신은 서버 담당 [PR #67](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/67) 결과를 참조한다.

## 부하 장애와 AWS 지표 수집

11:30~12:05 KST, CloudShell에서 aws cloudwatch get-metric-statistics를 사용하여 EC2(300초), RDS/Redis/ALB(60초)의 통계를 수집했다. 실제 사용자 첨부 CLI에서 추출한 [숫자 원문 발췌](../verification/1202-cloudwatch-metrics.log)는 405개 행이다. 같은 계정의 관리 식별자와 실제 주소는 공개본에서 제외했다. 원본 파일은 12:27:44 KST 업로드이며 실행 시각과 구분한다.

- 12:01 초기 1,000 VU: k6 총 6,727, HTTP503 4,618, status0 1, P95 1,550ms. CloudWatch Target5XX 4,618, RequestCount 7,208, P95 1.3221806223583479초. 요청 집계 구간과 대상은 다르다.
- RDS DatabaseConnections 최대37, RDS CPU 최대6.49%, Redis EngineCPU 낮음, Worker CPU 최대12.27%/13.46% (5분). MariaDB max_connections=30이라는 AWS 담당 확인 보고와 팀 로그를 연결한다. 실제 DB 오류 원문은 미확보이며 연결수 그래프만으로 DB 내부 오류를 단정하지 않는다.
- 서버 담당 PR #63: Redis pool 8→32, 포화 시 요청 단위 DB 우회, HikariCP 도입, DB_POOL_MAX 4로 조정. 최대 surge 포함 6 Pod가 모두 개선 버전일 때 6×4=24 연결로 계산되나 구버전 DriverManager에는 이 제한이 적용되지 않는다. 팀원 배포 이후 Blue Redis 환경 누락을 복원하고 MISS1/HIT9를 확인했다.
- CPU cgroup 통계: 관리 EC2에서 cpu.max=50000 100000(500m), 15:01:46 누적 throttled 354/1875(18.87%), 356/2097(16.98%)는 시험구간 delta가 아니다. 15:26:23~15:29:52 관측 delta 16/888, 28/980; 정확한 60초 시험 범위는 아님. 500m/1000m A/B 모두 300 VU PASS, 1000m의 유의한 개선 미관측; 500m 복원. 신규 Pod 직후 일시 지연의 인과는 미확정. pods/exec 및 HPA list 제한 유지.
- 최종 Blue 운영 72c29ee, 양 슬롯 DB_POOL_MAX=4 표시, Pod4 Running/restart0 및 DB/storage UP. 아래 수치는 CI/CD 담당 k6 결과이며 AWS 담당의 단독 시험 실적이 아니다.

| 조건 | 총 요청 | 실패 | P95 | 판정 |
| --- | ---: | ---: | ---: | --- |
| 초기 1,000 VU | 6,727 | 4,619 | 1,550ms | 12초 FAIL |
| 최종 1,000 VU (15:55:47) | 55,095 | 6 | 200.73ms | 60초 PASS, 503=0 |
| 1,500 VU (16:00:27) | 83,183 | 58 | 198.08ms | 60초 PASS, 1,363.49 RPS |
| 2,000 VU (16:01:58) | 17,896 | 636 | 287.18ms | 12초 FAIL, 응답 미수신 |

최종 캡처 L03 RDS 연결4→6, L05 Redis CurrConnections 69(15:54~16:03 KST 범위), L04 ALB 건강 대상 각 2, 소량 5XX 점과 요청·지연 지표를 확인했다. 정확한 순간 최대값과 장기 SLA는 확인되지 않는다. 1,500 VU는 시험 조건 중 최고 통과 규모이지 실제 동시 사용자 수/지속 용량 보장이 아니다. 2,000 VU 원인은 미확정. 추가 부하 종료. [팀 상세](../../cicd/verification/1202-performance-final.md) · [실측 CSV](../../cicd/verification/1202-performance-observed.csv) · [팀 실제 지표 캡처 색인](../../cicd/evidence/1202-afternoon-screenshot-index.md).

## 비용·저장소 확인

실제 비용 CLI 첨부에서 Cost Explorer us-east-1, UnblendedCost, 11/25~12/03(End exclusive), Credit/Refund 제외 및 서비스별 그룹을 확인했다. Business Support+ 0.968426 USD 표시. SSM SecureString → Lambda(전용 IAM ce:GetCostAndUsage, ssm:GetParameter) → Slack; EventBridge Scheduler rate(4 hours)는 담당자/팀 보고. 실제 Slack 비용 리포트 12:06 KST 수신 화면 O03 확인. 수동 호출과 예약 호출을 식별하는 CloudWatch invocation 원문은 없으므로 자동 실행 성공을 확정하지 않는다. Budgets 3 조건 기존 유지, 80% 경고 수신은 앞선 어시스턴트 보고로 원문 재확인 필요. 지원 해지 및 환불 여부 미확인. 비용 기준/기간을 통일하고 초과 과금 확인.

별도 시험 파일의 실제 캡처 A03/A04에서 kubectl exec의 Blue/Green EFS 동일 SHA-256, S3 익명 직접 403/CloudFront 200 및 재다운로드 SHA 일치를 확인했다. 11/27 이관 JPG와 별도 신규 테스트 파일이며 전체 동기화 운영 재개가 아니다. 중간보고 문안에 수동 Job 23초 및 예약 정지로 기재되어 있으나 이 두 캡처만으로 Job 원문/예약 상태를 확정하지 않는다. 11/27 이관 건수·해시 실측은 기존 자료 유지.

## 남은 협업 및 제한

- 강찬영: 후보 template의 DB_POOL_MAX/REDIS_* 및 Secret 참조 지속성, readiness와 워밍업, 실제 IAM 80 지역 context/guard recovery 별도 검증.
- 이준호: DB 오류 원문 및 pool 지표, 문의 Slack 수신 확인은 팀원 PR #67과 연결, 노출 가능 웹훅 폐기/재발급 확인.
- 이우빈: Lambda 예약 invocation, 비용·지원 청구/환불, Terraform/IAM 임시 정책 회수, 최종 Helm/설정 원문, S3 예약 재개와 FILE_BASE_URL을 대조. 성능 부하 원시 JSON과 CPU 시험 정확한 delta 미확보.
- 공통 Slack/메일·네트워크 범위 차이는 #45에 기존 합의를 남기고 공용 설계나 점수 기준을 임의 변경하지 않는다.

[출처·캡처 색인](../verification/1202-source-index.md).
