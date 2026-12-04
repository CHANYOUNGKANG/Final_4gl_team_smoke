# 2026-12-04 DAY7 — 팀 합본 및 시연 영상 준비

담당: 이우빈. 2026-12-04 17:24 KST까지의 프로젝트 대화 검색 및 Library 등록 자료/본문을 대조했다. **산출물 준비 기록이며 신규 AWS 실행이나 실제 영상 촬영 완료가 아니다.** 전날 저녁 결과는 [12/03 재다운로드](1203-public-download-recheck.md)에 원래 날짜로 보완한다.

## 자료 및 출처

| 시각(KST) | 자료 | 확인 범위 |
| --- | --- | --- |
| 08:50:58 | 프로젝트 대화 | 네트워크·AWS 두 파트 합본 통합 사용자 요청 검색 회수; 대화 제목 전체 원문 미회수 |
| 08:57:42 | SMOKE-Team-Final.pdf | Library 등록 |
| 09:04:41 | SMOKE-Team-Final.pptx | 등록 및 AWS 범위 본문 확인 |
| 09:04:44 | 합본 제작 | 이전 어시스턴트 보고: 93장, 개인 18장, 자체평가 및 일부 팀원 노트 미완료 |
| 10:35:24 | SMOKE-Team-Final (2).pptx | 실제 첨부 등록, AWS 슬라이드/노트 선별 열람 |
| 10:47:22~23 | SMOKE-Filming-Kit.zip, SMOKE-Checklist.html, 00-Team-Director.pdf, 01-Junho-Server.pdf, 02-Woobin-Network-AWS.pdf, 03-Chanyoung-CICD.pdf, 각 담당 AI용 TXT, Team-Message.txt | 등록 목록, 팀 공통/우빈 PDF 본문 확인; ZIP 전체 열람은 아님 |

공통 매뉴얼 11쪽, 우빈 매뉴얼 21쪽(12/04 검토). 합본 93장 순서: 개요1~6, 서버7~28, 네트워크29~34, AWS35~46(12장), 배포47~56, 공동 검증57~69, 근거70~90, 회고·종료91~93. [12/03 발표 연습본](1203-presentation-review.md)의 9장·상세 9개는 이전 버전으로 보존. 전체 화면·노트·숨은 정보의 공개 검수를 완료하지 않았으므로 PDF/PPT/ZIP/HTML/TXT 원본은 게시하지 않는다.

## 담당 촬영 계획 (미실행)

공용 [설계](../../docs/architecture/README.md), [인수 기준](../../docs/requirements/README.md), [인계표](../../docs/delivery/README.md)를 재사용한다.

| 장면 | 방식 | 내용 및 기존 근거 |
| --- | --- | --- |
| W01 | 필수 촬영 · 네트워크 | 사내 개발 PC→GitHub; AWS 신규 구축 아님 |
| W02 | 기록 | [11/27 원본/RDS](../migration/1127-source-and-target-evidence.md) 게시글14·첨부 정보1·문의6 |
| W03 | 필수 촬영 | 기존 글·다운로드·크기/SHA 비교; [12/03 기록](1203-public-download-recheck.md) 대체 가능 |
| W04 | 필수 촬영 | 사용자 요청 경로·EKS·ALB 조회; [VPC 기존 화면](../evidence/1126-vpc-map-masked.png) |
| W05 | 공동 | Fedora 변경 및 GitHub 커밋; 찬영과 동일 사건 식별자 |
| W06 | 공동 | 전환 전후 사용자 응답; [기존 HTTPS 공동 시험](../../cicd/verification/1202-final-release.md) |
| W07 | 기록 | [워커 교체·Pod 편중 및 재분산](1201-worker-and-descheduler.md) · [294건 CSV](../verification/1201-worker-https.csv) |
| W08 | 공동 | 준호와 문의 접수/수신 연결; [기존 12/02 문의 #13](../../server/verification/1202-ops-check.md) |
| W09 | 필수 촬영 | [CloudWatch 경보·운영 알림](1130-monitoring-and-budget.md) |
| W10 | 기록 · 여유 시 | [EFS 파일 공유와 S3/CloudFront 전달](1202-storage-and-recovery.md) |
| W11 | 기록 · 여유 시 | [별도 RDS 복원과 S3 버전 복구](../migration/1130-sync-cloudfront-recovery.md) |
| W12 | 기록 | [AWS 지표](1202-performance-and-cpu.md), [팀 성능 실측](../../cicd/verification/1202-performance-final.md) |

필수 4/공동 3/기록 5장면. 신규 배포는 팀 합의·승인 후 담당자가 실행하며 전환 전 화면부터 확보한다. 장애·삭제·고부하·운영 변경을 촬영만을 위해 재실행하지 않는다. 미승인 시 기존 기록으로 대체. 제출물은 가린 영상 또는 기록·출처와 사건/촬영일, 구간, 관찰값, 제한, 연결 장면이다. 실제 녹화본·내보낸 제출표는 검색에서 미확보.

## 인계와 남은 검증

준호와 W02/S03 이관 기준, W08/S07 문의 동일 사건을 연결한다(새 문의 미승인 시 기존 #13). 찬영과 W05/06의 변경 SHA, 빌드 번호, 이미지 digest, 운영 응답을 연결한다. 성능은 PR #63·AWS 관측·CI/CD 시험을 묶되 1500 VU 단기 PASS와 2000 VU 조기 중단을 구별한다. 38초/95초와 294/294는 12/01 통제 워커 교체 관측이며 전체 SLA가 아니다. RDS 12분35초는 DB Available 관측으로 서비스 RTO와 구분한다.

기존 AWS1~4 각 2/2는 [공식 Issue #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1) 및 evidence.json 기준으로 유지한다. 신규 IAM/콘솔/CLI 출력, Scheduler 실제 예약 호출, Lambda 배포본 동일성, 임시 권한 회수, guard 강제 종료 복원, 첨부/캐시 우회 부하 및 2000 VU 원인, S3 예약 동기화·Redis HA 운영 방침은 미확인이다. Personal Context 검색은 전날 시작 대화의 후속 메시지도 포함했으나 전체 원문/제목·시각이 반환된 것은 아니다. 개인·다른 학습 자료 제외. 기존 4인 설계·VPN·알림 범위는 [#45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45), [#11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)의 기존 합의 사항이며 공용 설계·IP·버전·점수 산식은 수정하지 않는다.
