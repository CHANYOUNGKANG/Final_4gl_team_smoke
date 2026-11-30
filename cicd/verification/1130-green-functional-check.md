# 2026-11-30 DAY3 — 실제 Green 업무 앱 검증
## 증거의 출처와 범위
- 11/27 [후보 patch 실행 발췌](1127-day2-afternoon.log) 및 [PR #25](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/25): Ansible 후보 변경, PVC Bound RWX 및 dry-run 성공, ALB 변경 없음.
- 11/30 오전 대화 「프로젝트 진행상황 확인」의 당시 검증 결과 요약 회수: 실제 Green 두 Pod, health/version/공지/첨부, 교차 Pod CRUD 및 ALB 상태 확인. 해당 Jenkins 콘솔 전체·캡처 원본은 이번 회수에서 확보되지 않아 아래는 관찰 결과 요약이며 원문 로그 재현이 아니다.
- AWS 담당자의 DAY3 인계(사용자 전달): Green 및 데이터 계층 결과를 교차 확인. 인계 보고와 직접 실행 발췌를 구분한다.
## 확인 결과
| 항목 | 관찰 결과 |
| --- | --- |
| Green 이미지 | JSP 1.1.0, commit 66d6544 (11/27 CI #8 이미지); 오늘 CI #18의 3a5cb45와 구별 |
| 후보 상태 | Green 두 Pod /health HTTP 200, status/db/storage UP; /version 정상; 양쪽 TG Healthy 2개씩 |
| 공지 조회 | 실제 RDS 게시글 14건, 게시글 ID 17 |
| 기존 첨부 | 첨부 ID 8 다운로드, 189525 bytes, 온프레미스/EFS/S3/JSP 다운로드 SHA-256 일치 |
| 실제 RDS 검증 API | smoke-notice-green-check #1 성공 기록: 생성 201, 다른 Pod 조회 200, 삭제 204, 삭제 후 404; 원본 콘솔 미확보 |
| ALB | 마지막 확인 Blue 100 / Green 0; Blue 정적 test-v2, Green 실제 JSP; Green health /health, Blue / |
| Slack | 초기 HTTP 403 invalid_token 실패 기록, 이후 10:47 KST smoke-slack-test #4 SUCCESS, HTTP 200 및 #smoke-alerts 수신. Secret Text ID slack-webhook-jenkins만 기록. PR #34 main 병합, 실제 배포 잡 알림은 미확인 |
## 인계 설정 (민감값 제외)
EKS smoke-eks / namespace notice / ECR smoke-notice / 두 AZ 노드 Ready 보고. notice-blue/green, notice-blue-svc/notice-green-svc, smoke-blue-tgb/smoke-green-tgb, IP TG, 8080. MariaDB 10.11.19, boarddb, boarduser, 3306, DB_DDL=validate, APP_SEED=false. smoke-attachments-pvc RWX, /var/smoke/attach, UID/GID 1500:1500, smoke-notice-secret (DB_PASSWORD/ADMIN_KEY/CHECK_TOKEN 키 이름만).
## AWS DAY3 인계 보고 (담당자 실적)
- EFS→S3 매분 CronJob 예약 동기화, 신규 파일 반영 관측 24초, SHA 일치. 현재 비용 절감으로 suspend 상태.
- CloudFront/OAC 구축, S3 익명 직접 접근 403, CloudFront HTTPS 다운로드 200 및 Cache Hit 보고. 서비스 ALB HTTPS와 별개.
- FILE_BASE_URL은 아직 적용하지 않음. 예약 동기화 지연/정지 상태에서 신규 파일의 다운로드 실패를 방지하기 위해 EFS 직접 다운로드 유지; 동기화 재개 및 fallback 검증 후 협의.
- 서비스 도메인 등록 AWS 지원팀 처리 중, ACM/ALB HTTPS 대기. 리스너 ARN 변경 시 IAM/전환 설정 인계 필요.
## 남은 확인과 안전선
- 실제 게시판 신규 첨부 업로드→다운로드(기존 파일 조회와 구분), 양쪽 실제 JSP 버전, 승인된 최초 Green 전환 후 기존 Blue 교체 및 /health 설정, 동적 CI→CD→Release 연쇄, 실제 앱 정상 전환/실패 롤백/연속 요청 실측, 실제 배포 Slack 알림 수신, SNS/SQS 메일 연동은 미확인.
- Blue가 정적 앱인 상태에서 복귀를 업무 복구로 계산하지 않음. 기존 정적 잡 반복 실행 금지. 비밀값 및 관리 주소 비공개.
- CICD3: 기존 후보 배포 실행 기록 + 실제 Green 상태·기능 확인으로 실행 근거 등록. CICD4는 실제 업무 앱 양쪽 전환/복귀 미확인으로 1/2 유지.
