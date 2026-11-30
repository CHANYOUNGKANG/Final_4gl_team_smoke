# 실제 JSP 통합 release 잡 (DAY3)
- 새 Pipeline 이름 smoke-notice-jsp-release, Pipeline script from SCM / 같은 공개 저장소 / */main / cicd/jenkins/Jenkinsfile.notice-jsp-release, 트리거 없음. 기존 SMOKE_ANSIBLE_HOST, SSH 및 slack-webhook-jenkins Credential 재사용. 기존 정적 잡 수정/실행 금지.
- 첫 시험 RELEASE_MODE=ROLLBACK_TEST, CONFIRM_TEST_TRAFFIC_CHANGE=true, candidate 세 값 공란. 활성 슬롯 동적 발견, 두 실제 JSP 빌드 및 각 Pod /health·/notices 검사, 두 TG /health·Ready IP 일치, 후보로 전환 후 합성 실패를 발생시켜 원래 활성 슬롯 복귀. 실제 장애가 아닌 합성 실패 시험. 동시에 연속 /health와 /notices HTTP 샘플, elapsed_s 및 CSV archive, Slack 결과 통지. 변경 전 호스트 공유 lock·비공개 리스너 백업, 외부 변경 감지 시 덮어쓰지 않음. 강제 종료 및 제어 호스트 장애 시 자동 복귀 보장하지 않음. 로그 보고 수동 복구 협의.
- SWITCH 모드는 준비된 후보로 전환 후 유지. DEPLOY_SWITCH는 승인된 CI commit/tag/digest를 ECR 대조, 비활성 후보의 이미지 및 AZ 분산 템플릿 갱신, rollout·TG·Pod 검사 후 전환, 실패 시 기존 활성 라우팅 복귀. 활성 앱 이미지가 동일하면 no-op. 두 앱의 DB·EFS 계약 유지; 스키마 변경은 별도 검토. /notices는 읽기 전용 검사이며 관리자/첨부 시험을 자동 재실행하지 않음.
- auto handoff: 첫 수동 Jenkins 시험 통과 및 팀 승인 후에만 Jenkins CI Job 환경 NOTICE_AUTO_DEPLOY=true 설정. main SCM 자동 publish, 이전 성공 커밋과 app/ 또는 cicd/docker/ 변경이 존재할 때만 큐잉. 문서/README 봇 변경만으로 배포하지 않음. CI executor 교착 방지를 위해 wait:false; 하위 빌드 결과 별도. 하위 잡 SCM main, 후보가 현재 소스와 일치해야 함. 설정 전 자동 전환 없음.
- HTTPS 리스너 추가 시 현재 HTTP 80 전용 실행기는 안전 차단. ACM/ALB 인계 후 권한·실제 서비스 URL 수정 필요.
- CI/CD 검증은 이 PR의 오프라인 테스트와 실제 Jenkins 실행을 구분. 실제 JSP 자동 전환/롤백 성공 전 CICD4 실행점수 등록하지 않음.
