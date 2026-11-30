# DAY3 · 11:31–12:30 실제 JSP 통합 실측 (사용자 화면 발췌)
- Green Pod 두 개에 각각 loopback port-forward, PVC 5Gi Bound RWX, health status/db/storage UP, commit 66d6544. PVC list 제한은 RBAC, 이름 지정 get 정상.
- 실제 게시판 POST multipart: TEST_ID SMOKE-CICD-20261130-112812, Pod1 upload HTTP 302, post ID 19, Pod2 view 200, file ID 9, download 200, 원본/다운로드 159 bytes, SHA-256 f1c0889d7520c87c583c5311b0dc6b595ba9b4b8d298d47b40b2e9212e9ed769, DB SHA MATCH True, CROSS-POD ATTACHMENT TEST SUCCESS. ZIP CLI 미설치로 Python zipfile 사용. 관리자 키 화면 미출력. 테스트 데이터 정리 별도 확인 대기.
- Blue100/Green0, Green TG Healthy2 확인 후 최초 수동 Green100/Blue0 변경. 즉시 ALB /health 404 1회, 이후 실제 Green 66d6544 health 검사 3연속 PASS 및 GREEN SWITCH SUCCESS. 실패 0회로 기록하지 않음; 실제 자동 롤백은 미실행.
- 비활성 Blue 후보 ECR CI #18 commit 3a5cb45, digest b0b39750… . 최초 ecr:DescribeImages 권한 거부로 patch 전 중단, AWS 담당자 권한 부여 후 dry run PASS, patch SUCCESS, rollout SUCCESS. Blue/Green 같은 앱 버전 1.1.0, 다른 커밋 및 immutable 이미지.
- AWS 담당자 추가 인계: Blue TG /health 적용, 양쪽 Healthy2, CloudWatch 경보7개/dashboard smoke-monitoring 구축 보고. Blue 동일 워커 배치 개선 요청.
- 12:29경 비활성 Blue에 AZ topologySpreadConstraints(maxSkew1,minDomains1,DoNotSchedule,nodeTaintsPolicy Honor,matchLabelKeys pod-template-hash) 적용, rollout 성공. 새 Blue 2개, 기존 Green 2개 각각 두 워커에 1개씩 Running/restart0. 이전 Blue terminal Error 1개 관측, 종료 원인 미확인. 정상 상태 분산 성공; 워커 장애 복구 자체는 미검증.
- 실제 서비스 Green100 유지. Green 기존 배치 정책은 다음 비활성 배포에서 개선. 원본 화면의 계정/IP/관리 정보는 공개 저장소에 복제하지 않음.
