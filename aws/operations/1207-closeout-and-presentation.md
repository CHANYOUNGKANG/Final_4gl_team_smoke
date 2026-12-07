# 2026-12-07 — AWS 종료 정리 및 최종 발표 자료 대조

담당: 이우빈 · Network/AWS. 수집 기준 2026-12-07 17:24 KST 부근. 이 문서는 프로젝트 종료에 따른 실제 사용자 제공 출력과 후속 보고, 발표 산출물을 구분해 기록한다. 이번 GitHub 게시 과정에서는 AWS에 접속하거나 삭제 명령을 실행하지 않았다. 기존 구축 및 실측 자료를 삭제하지 않는다.

## 1. 종료 정리 목적과 확인한 자료

실습 종료 후 불필요한 과금 자원을 남기지 않는 것이 목적이다. 이전 [요구사항](../../docs/requirements/README.md)의 잔여 과금 자원 확인 조건과 [비용 기록](1202-cost-monitoring.md)을 참조한다. 최종 발표 전에 증빙을 보존하며 종료하는 작업으로, 신규 인프라 구축이나 운영 서비스 재개가 아니다.

| 시점(KST) | 자료 | 근거 종류 |
| --- | --- | --- |
| 12:17:03 등록 | 붙여넣은 텍스트(1)(20261207-031706).txt | 프로젝트 첨부 원문 117행 직접 열람: root 작업 디렉터리·kubeconfig 오류 |
| 12:19:41 등록 | 붙여넣은 텍스트(1)(20261207-031944).txt | 프로젝트 첨부 원문 206행 직접 열람: 일반 사용자 경로, Terraform state/plan, kubectl 조회 |
| 15:28:57 메시지 | 「AWS 리소스 정리 순서」 사용자 제공 최종 CLI 결과의 검색 회수 요약 | EC2/EKS 등 주요 자원 없음, Backup 복구지점 0, 기본 VPC만 남았다는 결과 요약. 명령별 최종 출력 전문 미확보 |
| 15:39:24 메시지 | 같은 대화의 사용자 보고 | AWS Support 예외 해지 요청에 답변 제출, 해지 확정과 구분 |
| 15:40:21 메시지 | 같은 대화의 사용자 보고 | Cloudflare는 팀원 담당, 자동갱신 미설정 추정은 확인값이 아님 |

앞의 등록 시각은 실제 명령 수행 시각이 아니다. 검색에서 대화 전체와 정확한 모든 명령 수행 시각은 반환되지 않았다. [공개용 실제 출력 발췌](../verification/1207-cleanup-preflight-observed.log)에는 원문에서 확인한 안전한 부분만 순서대로 남겼다. 실제 호스트, IP, ARN, 계정 및 자원 식별자는 제외한다.

## 2. 종료 전 점검 — 오류와 해결

| 단계 | 직접 확인한 출력 | 해석 |
| --- | --- | --- |
| root에서 기존 Terraform 경로 진입 | 두 경로 모두 No such file or directory, pwd는 /root, state list는 No state file was found! | 다른 사용자 홈을 조회한 상태 |
| root에서 plan -destroy | No changes. No objects need to be destroyed. | 잘못된 작업 디렉터리 결과이며 삭제 성공 증거가 아님 |
| root의 kubectl | current-context is not set, localhost 연결 거부 | 클러스터가 없어졌다는 뜻이 아님 |
| ec2-user의 EKS 작업 경로 | default workspace, state에 aws_eks_cluster.smoke 및 aws_eks_node_group.workers | 올바른 기존 Terraform 구성 위치 확인 |
| EKS destroy plan | Inconsistent dependency lock file; Helm provider 버전 미선택 | Terraform은 init -upgrade 안내, 실제 해당 명령 실행 및 destroy 성공 출력은 두 첨부에서 미확보 |
| ec2-user의 Ansible 작업 경로 | default workspace, aws_instance.ansible 1개, Plan: 0 to add, 0 to change, 1 to destroy. | 계획일 뿐 삭제 아님 |
| Ansible EC2 plan 환경 | ap-northeast-2a, t3.micro, public IP 미할당, root volume gp3 15GiB 및 종료 시 삭제 설정, IMDS 토큰 required | 실제 기존 자원 조회 결과; 신규 생성 아님 |
| kubectl 재조회 | 노드 list 권한 yes, 두 노드 Ready (v1.37.1-eks-9adbfea), Ingress 없음 | 정상 사용자 컨텍스트 복귀 및 삭제 전 EKS 존재 확인 |
| 서비스 의존성 | Blue/Green ClusterIP 각 1, TargetGroupBinding 2개, EFS PV/PVC 5Gi RWX Bound·Retain | 삭제 전 연결 상태. 이 상태만으로 ALB/EFS 삭제를 증명하지 않음 |
| 예약 작업 | Descheduler 5분 및 S3 sync 1분, 모두 Suspend=True·Active=0 | 조회 시 예약 작업 정지, 실제 삭제 및 예약 호출 성공과 별개 |

실행 위치는 기존 관리 EC2의 ec2-user 홈과 root 홈을 구분한다. Terraform state 파일의 존재는 ls에서 확인했으나 state/변수 파일 원본은 확보하거나 게시하지 않았다. 원본 구성 전체를 복원하지 않는다. 실제로 관찰한 명령은 발췌 파일에 남겼으며 삭제 명령을 재현한 실행 스크립트는 만들지 않았다.

## 3. 후속 종료 상태와 비용

15:28:57 KST 사용자 메시지의 검색 회수 요약에 따르면 EC2·EKS·RDS·ElastiCache Redis·EFS·S3·ECR 등 주요 프로젝트 자원 없음, Backup 복구지점 0, CloudWatch·Lambda·Scheduler·SNS·SSM·ACM·OIDC 없음 및 기본 VPC만 잔존하는 결과가 보고되었다. 이는 직접 확보한 12시대 삭제 전 원문과 다른 시점이다. 최종 CLI 전문이 반환되지 않아 서비스별 삭제 성공 및 모든 리전의 잔여 자원 0을 독립 검증했다고 쓰지 않는다. 검색되지 않은 NAT Gateway/EIP/ALB/CloudFront/Route 53 최종 재조회, IAM 잔존 권한 및 비용 청구 전체는 별도 확인 범위다. 이전 대화 발췌의 EC2 key pair 조회는 빈 배열이었으며 Route 53 조회에는 당시 public hosted zone 1개가 표시되어 있었다. 해당 zone의 최종 삭제 출력은 이번 수집에서 확보되지 않았다.

Business Support+는 15:39:24 사용자 보고 기준 예외 해지 요청 답변을 제출했다. 최종 승인·플랜 변경 반영·환불·청구 확정은 확인되지 않았다. Cloudflare는 팀원 관리 범위이므로 변경하지 않는다. 과거 [비용 보고](1202-cost-monitoring.md)에서 확인한 수치와 종료 후 비용을 혼용하지 않는다.

후속 확인은 지원팀 최종 회신과 반영된 지원 플랜, 최종 비용 청구, 남아 있는 글로벌/리전별 과금 자원 및 권한을 대상으로 한다. 과거 구축 환경을 다시 만들거나 삭제/시험을 재실행하지 않는다. 새로운 실행 증빙이 확보될 때만 날짜를 명시해 보완한다.

## 4. 최종 발표 자료 및 기존 실측 연결

| 파일/기록 | 직접 확인 범위 |
| --- | --- |
| 스모크_최종프로젝트_최종본.pptx (12/07 14:01:51 등록, 105,123,319 bytes) | 실제 파싱 결과 89장, 담당 33~50장 및 70~71장 제목·본문 선별 대조 |
| SMOKE_이우빈_8분_낭독용.txt (12/07 15:53:50 등록, 6,185 bytes) | 82행 본문 전체 열람. 영상 포함 약 8분 목표, 50장 영상 2분40초 안내, 51장·72장 인계 |
| SMOKE_이우빈_현장발표대본.pdf/.docx | 15:53:47/48 등록 목록 확인. 전체 화면 보안 검수 전 원본 미게시 |
| [발표 사이트 원본](../../docs/showcase.html) · [PR #83](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/83) | 최신 main에서 원고 반영 커밋 확인, p033/p050/p070/p071 등 담당 및 본문 대조. 70~71장도 이우빈 담당으로 이미 반영됨. 이번 게시에서 중복 수정하지 않음 |

[이전 93장 제출 PPT 목록](../../docs/submissions/README.md)과 오늘의 89장 발표용 PPT는 별개 버전이다. 영상 160초는 대본에 적힌 재생 계획이며, 이번 수집에서 새 영상 파일의 실제 길이·전수 화면 검증을 하지는 않았다. 이전 [115초 합본](1205-demo-final-review.md) 및 루트 README의 전체 팀 영상은 각각 별도 자료다. 발표 사이트는 저장소 HTML을 확인했으며 브라우저 배포 자체의 실시간 상태를 새로 시험하지 않았다.

| 발표 탐색 창 번호 | 기존 실측 출처와 설명 범위 |
| --- | --- |
| 33~38 | 사내 개발망·방문자망 차단·GitHub 시험 브랜치, [12/05 시연 기록](1205-demo-final-review.md) 및 [12/03 시험 커밋](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/commit/87cf6743435648585d464a293d97cbb8becf3332) |
| 39~42 | AWS VPC/2AZ EKS/HTTPS, [EKS 접근](../infrastructure/1127-eks-access-and-controller.md) · [HTTPS](../infrastructure/1201-https-and-rbac.md) |
| 43~45 | [14/1/6 이관](../migration/1127-source-and-target-evidence.md) · [공개 다운로드](1203-public-download-recheck.md) · [EFS/S3/CloudFront 별도 시험](1202-storage-and-recovery.md). 문의는 건수 비교로 제한 |
| 46~47 | [워커 교체·재분산](1201-worker-and-descheduler.md) · [294건 CSV](../verification/1201-worker-https.csv). 앱 Pod가 없던 워커 교체; 마지막 측정 이후 10초에 노드 제외 관측. 전체 무중단/서비스 RTO로 확대하지 않음 |
| 48~49 | [RDS PITR·S3 버전 복구](../migration/1130-sync-cloudfront-recovery.md) · [CloudWatch/비용](1202-cost-monitoring.md). 12분35초는 별도 DB Available 관측 |
| 50, 70~71 | 영상 안내와 AWS 알림 설명, [경보](1130-monitoring-and-budget.md) · [비용 수동 테스트·실제 수신](1202-cost-monitoring.md). 4시간 주기 설정과 모든 예약 호출 검증을 구분 |

당일 발표 준비는 확인한 결과물이며, 발표 실제 실시/학원 최종 접수 완료는 확인하지 않았다. 제출 원본 및 PPT·영상·민감한 CLI 원본은 공개 검수 전 게시하지 않는다. 신규 이미지 0장. 실제 AWS 이정표 8/8은 과거 구축·실행 검증 기록이며 종료 후 현재 가동 상태를 의미하지 않는다. [공식 Issue #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)과 기존 evidence.json을 보존한다. 초기 공용 VPN/메일 설계와 최종 3인 발표 범위 차이는 기존 [회의 결정](../../docs/submissions/meeting-decisions.md)과 루트 README에 연결하고 변경하지 않는다.
