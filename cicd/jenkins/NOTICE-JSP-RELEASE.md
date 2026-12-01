# 실제 JSP 통합 release 잡 (DAY3)
- 새 Pipeline 이름 smoke-notice-jsp-release, Pipeline script from SCM / 같은 공개 저장소 / */main / cicd/jenkins/Jenkinsfile.notice-jsp-release, 트리거 없음. 기존 SMOKE_ANSIBLE_HOST, SSH 및 slack-webhook-jenkins Credential 재사용. 기존 정적 잡 수정/실행 금지.
- 첫 시험 RELEASE_MODE=ROLLBACK_TEST, CONFIRM_TEST_TRAFFIC_CHANGE=true, candidate 세 값 공란. 활성 슬롯 동적 발견, 두 실제 JSP 빌드 및 각 Pod /health·/notices 검사, 두 TG /health·Ready IP 일치, 후보로 전환 후 합성 실패를 발생시켜 원래 활성 슬롯 복귀. 실제 장애가 아닌 합성 실패 시험. 동시에 연속 /health와 /notices HTTP 샘플, elapsed_s 및 CSV archive, Slack 결과 통지. 변경 전 호스트 공유 lock·비공개 리스너 백업, 외부 변경 감지 시 덮어쓰지 않음. 강제 종료 및 제어 호스트 장애 시 자동 복귀 보장하지 않음. 로그 보고 수동 복구 협의.
- SWITCH 모드는 준비된 후보로 전환 후 유지. DEPLOY_SWITCH는 승인된 CI commit/tag/digest를 ECR 대조, 비활성 후보의 이미지 및 AZ 분산 템플릿 갱신, rollout·TG·Pod 검사 후 전환, 실패 시 기존 활성 라우팅 복귀. 활성 앱 이미지가 동일하면 no-op. 두 앱의 DB·EFS 계약 유지; 스키마 변경은 별도 검토. /notices는 읽기 전용 검사이며 관리자/첨부 시험을 자동 재실행하지 않음.
- auto handoff: 첫 수동 Jenkins 시험 통과 및 팀 승인 후에만 Jenkins CI Job 환경 NOTICE_AUTO_DEPLOY=true 설정. main SCM 자동 publish, 이전 성공 커밋과 app/ 또는 cicd/docker/ 변경이 존재할 때만 큐잉. 문서/README 봇 변경만으로 배포하지 않음. CI executor 교착 방지를 위해 wait:false; 하위 빌드 결과 별도. 하위 잡 SCM main, 후보가 현재 소스와 일치해야 함. 설정 전 자동 전환 없음.
- HTTPS 리스너 추가 시 현재 HTTP 80 전용 실행기는 안전 차단. ACM/ALB 인계 후 권한·실제 서비스 URL 수정 필요.
- CI/CD 검증은 이 PR의 오프라인 테스트와 실제 Jenkins 실행을 구분. 실제 JSP 자동 전환/롤백 성공 전 CICD4 실행점수 등록하지 않음.

## 12:39 첫 Jenkins 실행 오류 및 수정

사용자 콘솔: checkout 성공, release Python 단위 테스트 8/8 통과, 실제 release stage에서 CANDIDATE_COMMIT unbound variable로 SSH 호출 전 중단. Slack 실패 알림 발송 성공. 빈 문자열 파라미터가 환경에 없을 수 있으므로 Bash 기본값으로 초기화, 승인 누락은 false 유지. 실제 전환/롤백 미실행. 재실행은 ROLLBACK_TEST 및 명시 승인, 나머지 공란. 모의 SSH 회귀 테스트 추가.

## 12:43 실제 ROLLBACK_TEST 성공

[실행 결과](../verification/1130-jsp-live-rollback.md): 12:43 실제 JSP Jenkins ROLLBACK_TEST SUCCESS: Green→Blue 21.69초, 합성 실패→Green 자동 복귀 23.93초, HTTP 262/262(실패0), CSV·로그 아카이브, Slack 발송 성공. CICD4 실행 근거 등록. 전체 Git→CI→DEPLOY_SWITCH 자동 호출 및 신규 후보 배포 실측은 별도; 워커 장애·HTTPS·테스트 데이터 정리 미확인.

## 11/30 12:58 전체 자동 연쇄 성공

[실측 근거](../verification/1130-full-cicd-auto-release.md): 12:58 실제 자동 연쇄 SUCCESS: SCM→CI #25→JSP release, Blue 신규 1bf8322 patch·Ready2/Healthy2·기능 PASS, Green→Blue 전환 21.97초, HTTP 148/148·실패0, CSV/로그 아카이브, Slack 발송 성공. 하위 잡 약 6분57초(상위 CI 제외). 이전 합성 롤백 262/262와 별도 실측. 상위 #25 콘솔/해시 세부 및 워커 장애·HTTPS·시험 데이터 정리 별도.

## 12/1 HTTPS 인계 (변경 제안)
- 실제 서비스 도메인 notice.smokess.men (Cloudflare 부모 DNS에서 Route 53 서브도메인 위임). 사용자 터미널 15:21 KST: DNS 응답, HTTP 301, HTTPS 200, /health status/db/storage UP, Blue 1bf8322, 공지 목록 응답 확인. 계정 ID·IP·세션 쿠키는 기록하지 않음.
- 80 redirect 전용 / 443 HTTPS forward만 허용. 공개 요청은 인증서 호스트 검증 유지, Pod port-forward만 HTTP. 기존 가중치·대상 그룹·lock·백업·rollback 보호 유지. Redis 후보/벤치마크 공개 경로도 443 사용.
- 첫 Jenkins 검증은 VERIFY (승인 체크 없이, candidate 세 값 공란). 배포·가중치 변경 없음. 실제 테스트 결과 별도 등록. 기존 HTTP 전용 정적 잡 실행 금지.
- 자동 handoff는 계속 false. Green Redis ON 후보의 운영 전환은 별도 승인 및 데이터 정합성 검증 필요하므로 ROLLBACK_TEST/SWITCH는 아직 실행하지 않는다. 두 슬롯의 설정·무효화 계약과 IAM 443 ModifyListener 범위 확인 후 승인된 시험만 수행.
