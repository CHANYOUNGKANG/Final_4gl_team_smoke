# 2026-12-03 DAY6 — AWS 발표 자료 구성·검토 및 근거 연결

담당: 이우빈. **오늘은 발표 자료 제작·검토 기록이다.** 11/26~12/02의 구축 및 실측을 발표에 맞게 재구성했으며, 이번 수집에서 12/03 신규 AWS CLI/콘솔 작업이나 신규 장애·부하 시험 결과는 확인하지 못했다. 기존 확인 결과를 삭제하거나 새로운 실행으로 중복 기록하지 않는다.

## 당일 자료 및 범위

수집 기준: 2026-12-03 17:22 KST. 프로젝트 대화 검색 및 Library에서 다음 자료를 확인했다. 시각은 Library 생성/등록 또는 회수된 사용자 메시지 시각이며 실제 AWS 실행 시각이 아니다.

| 시각(KST) | 자료 / 근거 종류 | 확인 내용 |
| --- | --- | --- |
| 09:05:06 | 스모크 (팀명)_결과보고서.pptx — 파일 목록 | 팀 결과보고서 초안 존재 |
| 10:14:00 | 사용자 발표 일정 전달 — 대화 검색 회수 | 12/07 오후 수업 종료까지 제출, 12/08 오전 발표; 기존 공식 WBS의 기간은 임의 수정하지 않음 |
| 15:37:43 | 사용자 발표 범위 지시 — 대화 검색 회수 | AWS 본문·부록·대본에서 Slack 수신/전달을 분리하고 팀 공통 항목으로 처리 |
| 16:02:53~16:39:31 | AWS-01~04.png — 파일 목록 | 개별 슬라이드 자료 등록. 운영 콘솔 원본으로 간주하지 않음 |
| 17:00:35 | AWS-Speaker-Notes.pdf — 본문 확인; AWS-Slides-PNG.zip — 파일 목록 | AWS 표지·본문 9장·상세 9장에 해당하는 19쪽 발표 노트 |
| 17:13:17~18 | AWS-Reviewed-Slides.zip — 파일 목록; AWS-Rehearsal.pdf — 20쪽 본문 확인 | 목차·발표 대본·예상 Q&A·상세자료, 본 발표 권장 7분 30초 |
| 17:17:38 | SMOKER_결과보고서_수정본.pdf — 앞부분 본문 확인 | 86쪽 팀 보고서, 프로젝트 개요·3인 역할·수행 일정 확인; 기존 AWS 장을 신규 검증으로 간주하지 않음 |

슬라이드 화면에는 출처/증빙 문구를 넣지 않는다는 사용자 지시에 따라 이 문서에서 근거를 별도로 연결한다. PDF의 텍스트는 확인했으나 ZIP 전체 및 보고서 모든 화면의 보안 검수를 완료하지 않았으므로 PDF/PPT/PNG/ZIP 원본은 공개 저장소에 게시하지 않는다. 실제 캡처는 기존 마스킹 사본을 재사용한다. 당일 프로젝트 대화 전체의 제목·메시지 시각 및 원문이 모두 반환된 것은 아니며, IAM 권한 준비의 신규 출력도 미확보다. 네트워크 Fedora→GitHub 시연은 AWS 당일 구축으로 분류하지 않는다.

## 본문 구성 — 발표 연습본 기준

| 장 / 권장 시간 | 전달할 내용 | 기존 실행 근거 및 한계 |
| --- | --- | --- |
| 구분 표지 / 15초 | AWS 이관과 운영 검증 | [작업일지](../WORKLOG.md) |
| AWS-01 / 35초 | 클라우드 이관 목표와 담당 범위, 서버·CI/CD 역할 분리 | [이관 원본](../migration/1127-source-and-target-evidence.md) · [공동 권한·전환](../infrastructure/1202-permissions-and-release.md) |
| AWS-02 / 55초 | ALB → EKS 운영 슬롯 → RDS/EFS 등 저장소; AZ와 Blue/Green은 별개 | [공용 설계](../../docs/architecture/README.md) · [실제 VPC](../evidence/1126-vpc-map-masked.png) · [워커 분산](1201-worker-and-descheduler.md) |
| AWS-03 / 45초 | Jenkins → Ansible → private EKS API, IAM/RBAC 범위 | [실제 권한](../infrastructure/1202-permissions-and-release.md): 허용 7/차단 3, 지정 CronJob patch 권한은 특정 필드 전용 권한이 아님 |
| AWS-04 / 50초 | 11/27 원본/RDS 게시글 14·문의 6·첨부 정보 1, 게시글/첨부 비교값과 실제 파일 SHA-256 일치 | [이관 검증](../migration/1127-source-and-target-evidence.md) · [실측 발췌](../verification/1127-recovered-user-results.log); 문의 본문 전체 동일성까지 단정하지 않음 |
| AWS-05 / 40초 | 12/02 Blue/Green 공유 파일, 단발 S3 복사 후 직접 접근 403/CloudFront 200 및 해시 일치 | [스토리지](1202-storage-and-recovery.md); 11/27 원본 파일과 다른 시험 파일, 정기 동기화 중지 |
| AWS-06 / 80초 | 12/01 통제 워커 교체, Pod 4개 편중 발견, PDB와 Descheduler로 각 AZ 2개 | [워커·재분산](1201-worker-and-descheduler.md) · [294건 CSV](../verification/1201-worker-https.csv) · [최종 배치 화면](../evidence/1201-final-topology-pdb-https-masked.png); 앱을 비운 워커 대상, 측정은 기존 노드 제거 10초 전 종료 |
| AWS-07 / 45초 | RDS 시점 복원과 S3 버전 복구 | [복원 기록](../migration/1130-sync-cloudfront-recovery.md) · [RDS 관측 화면](../evidence/1130-rds-restore-duration-masked.png) · [S3 복구 화면](../evidence/1130-s3-version-recovery-masked.png); 12분35초는 DB Available 관측, 서비스 RTO 아님 |
| AWS-08 / 45초 | CloudWatch 모니터링 구성: ALB/Target 오류 구분, 대상·워커·DB 지표, 경보 상태 | [운영 기록](1130-monitoring-and-budget.md) · [7개 경보](../evidence/1130-cloudwatch-seven-alarms-masked.png) · [성능 분석](1202-performance-and-cpu.md); 한 경보의 강제 상태 전환은 모든 임계값의 실장애 시험이 아님 |
| AWS-09 / 40초 | 이관 결과와 다음 복구 시험 | 사용자 관점 서비스 복구시간 및 앱 실행 중 워커 장애 시험은 후속 계획 |

합계 450초(7분30초); 8분 기준 남은 30초는 전환·호흡 시간이다. 상세 자료 9개는 질의응답 시 사용한다.

## 발표 검토 시 유지할 구분

- 두 AZ 앱 배치가 AZ 전체 장애 대응이나 Redis HA를 보장하지 않는다. NAT 경로 공유 및 Redis 단일 노드의 한계를 설명한다.
- 12/01 워커 Ready 38초, 기존 목록 제외 95초, 294/294 정상 응답은 관측 구간의 서로 다른 지표다. 5분 Descheduler 실행 주기는 매회 퇴거를 의미하지 않는다.
- 12/02 CI/CD 공동 전환·복귀 698/698은 별도의 검증이다. AWS 개인의 전체 파이프라인 구현으로 표현하지 않는다. [팀 실측](../../cicd/verification/1202-final-release.md)
- 11/30 복원 DB의 게시글 15·문의 6·첨부 정보 2는 11/27 이관 시점의 14·6·1과 기준 시점이 다르다. 증가 원인까지 확정하지 않는다.
- Slack 전달/수신은 팀 공통 발표로 분리하되 [기존 AWS 비용·알림 기록](1202-cost-monitoring.md)과 [인계 #45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45)는 그대로 보존한다. 발표 범위 변경이 실제 알림 설정 제거 또는 요구사항 변경을 뜻하지 않는다.

## 남은 운영 확인

Scheduler 예약 호출 로그·실제 배포 Lambda와 v3 동일성, 임시 IAM 회수, 운영 설정 영속화와 guard 강제 종료 복원, 첨부 다운로드/캐시 우회 부하 및 2000 VU 응답 미수신 원인, S3 정기 동기화·Redis HA 운영 방침은 기존 DAY5 미확인 상태를 유지한다. 사용자 발표 일정과 공용 WBS의 차이는 팀 확인 사항이며 이번 작업에서 공용 요구사항·IP·버전·점수 산식을 변경하지 않는다. 기존 PR #69 및 [공식 진행률 #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1)의 AWS 8/8은 유지, 신규 가산 없음.
