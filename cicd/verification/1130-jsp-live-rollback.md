# 2026-11-30 실제 JSP Jenkins 자동 전환·복귀 검증

## 원본 및 범위
사용자 제공 Jenkins 콘솔 원본 (붙여넣은 마크다운 20261130-034343), 12:42:02~12:43:32 KST, smoke-notice-jsp-release, SCM checkout 7f3bfa84cbf21463e0bb9bf3e98dc5210e912155. 아래는 민감값을 제외한 실측 발췌 및 원본 SAMPLE 행 재집계이며 새 실행이 아니다. 빌드 번호는 원본에 명시되지 않아 미기록.

| 항목 | 실측 |
| --- | --- |
| Python 단위 테스트 | 8/8 PASS |
| 전환 전 활성 / 후보 | Green 66d6544 / Blue 3a5cb45 |
| 양쪽 실제 JSP Pod | 각각 Ready 2, Healthy 2, Pod HTTP PASS |
| ALB 전환 확인 시간 | 21.69초 |
| 합성 전환 후 실패 | synthetic post-switch assertion failure |
| 자동 복귀 확인 시간 | 23.93초 |
| 관측 HTTP 요청 | 262/262 성공, 실패 0 |
| 관측 구간 | 첫 샘플 0.011초 ~ 마지막 65.045초 |
| 최종 활성 | Green 66d6544 |
| Jenkins 결과 | SUCCESS |
| Slack 결과 | 발송 성공 (채널 실제 수신 화면은 별도) |
| 아티팩트 | jsp-release.log 및 jsp-continuity.csv 아카이브·fingerprint 확인 |

## 샘플 집계
원본의 SAMPLE 데이터 행 262개 직접 재집계. /health 131개, /notices 131개. 모두 HTTP 200 및 PASS.

| Phase | 요청 수 |
| --- | ---: |
| BASELINE | 28 |
| SWITCH | 88 |
| CANDIDATE | 32 |
| ROLLBACK | 94 |
| RESTORED | 20 |
| 합계 | 262 |

/health에서 Green 68회, Blue 63회 응답. /notices는 슬롯 식별 필드 없음(131회). 첫 Blue 응답 elapsed_s=20.518, 복귀 구간 첫 Green 응답 elapsed_s=52.028. 전환/복귀 확인 시간은 명령 시작부터 연속 정상 확인까지이며 첫 응답과 구분.

## 실제 release 단계 콘솔 발췌
```text
12:42:12 ACTIVE=green CANDIDATE=blue
12:42:16 SLOT green READY=2 HEALTHY=2 COMMIT=66d6544 POD_HTTP=PASS
12:42:21 SLOT blue READY=2 HEALTHY=2 COMMIT=3a5cb45 POD_HTTP=PASS
12:42:31 SWITCH REQUEST blue
12:42:53 SWITCH VERIFIED elapsed_s=21.69
12:43:01 RELEASE CHECK FAILED: synthetic post-switch assertion failure
12:43:25 ROLLBACK VERIFIED active=green elapsed_s=23.93
12:43:30 HTTP TOTAL=262 SUCCESS=262 FAILURE=0
12:43:30 JSP ROLLBACK TEST SUCCESS (synthetic failure)
12:43:30 Archiving artifacts
12:43:30 Recording fingerprints
12:43:32 Slack 발송 성공
Finished: SUCCESS
```

## 판정 및 남은 범위
CICD4 실제 업무 앱 ALB 전환·자동 복귀 및 연속 요청 인수 근거 충족. 실제 Pod/노드 장애가 아니라 합성 검증 실패이며, 무중단은 해당 관측 표본의 결과이지 모든 장애/트래픽 보장이 아니다. 두 빌드는 같은 표시 버전 1.1.0, 커밋·digest가 다름. 이번 잡은 사전 배포된 후보를 이용한 ROLLBACK_TEST. Git app 변경 → 자동 CI/ECR → 실제 DEPLOY_SWITCH 호출·후보 rollout·전환의 전체 연쇄 및 기능 변경 버전 시험은 별도. NOTICE_AUTO_DEPLOY 활성화 여부 미확인; 임의 활성화하지 않는다. 워커 장애 복구, HTTPS, 테스트 게시글/첨부 정리도 별도.

## Slack 수신 추가 확인

사용자 제공 #smoke-alerts 화면에서 `[배포] 성공 | smoke-notice-jsp-release #3 | ROLLBACK_TEST / ROLLBACK VERIFIED` 및 #1/#2 실패 알림 수신 확인. 롤백 시험의 하위 빌드 번호 #3 확정. 원본 화면은 관리 정보가 포함되어 공개 저장소에 복제하지 않음.
