# DAY3 · GitHub SCM → CI #25 → 실제 JSP 자동 release 성공

## 근거
사용자 제공 Jenkins 콘솔 (붙여넣은 마크다운 20261130-043938), 2026-11-30 12:51:48~12:58:45 KST. 민감 정보 제외 발췌·실측 샘플 재집계. PR #39의 OCI revision 라벨 및 검증 변경 병합 후 자동 연쇄 시험. 하위 잡 원본이며 CI #25 자체의 전체 로그·ECR tag/digest 값·하위 빌드 번호는 별도 미확보. 신규 커밋은 앱 기능 변경이 아닌 이미지 추적 개선과 문서 갱신을 포함한다.

| 항목 | 관측 결과 |
| --- | --- |
| 자동 실행 원인 | Started by upstream project "smoke-notice-ci" build number 25; originally caused by SCM change |
| checkout | 1bf8322fdadefc0f410366ffbdb530dd98503fa4 |
| 기존 활성/후보 | Green 66d6544 / Blue 3a5cb45 |
| 비활성 후보 patch | 12:52:09 |
| 신규 Blue Ready2/Healthy2 | 12:58:00, commit 1bf8322 |
| 양쪽 Pod 기능 확인 | POD_HTTP=PASS, Ready2/Healthy2 각각 |
| patch → 후보 Ready/TG 확인 | 로그 시각 차이 5분 51초 (rollout 및 TG 확인 합산, 원인별 분리 미측정) |
| 전환 확인 | 21.97초 |
| HTTP 표본 | 148/148 PASS, 실패 0, 36.547초까지 |
| 최종 활성 | Blue 100%, Green 0% (실행 종료 시점) |
| 하위 잡 실행 | 12:51:48~12:58:45, 약 6분 57초 (상위 CI 시간 제외) |
| 결과 | SUCCESS, Slack 발송 성공, 로그/CSV archive·fingerprint |

### 로그 발췌
```text
Started by upstream project "smoke-notice-ci" build number 25
originally caused by:
 Started by an SCM change
12:51:57 ACTIVE=green CANDIDATE=blue
12:52:01 SLOT green READY=2 HEALTHY=2 COMMIT=66d6544
12:52:04 SLOT blue READY=2 HEALTHY=2 COMMIT=3a5cb45
12:52:09 INACTIVE CANDIDATE PATCHED
12:58:00 SLOT blue READY=2 HEALTHY=2 COMMIT=1bf8322
12:58:00 SLOT green READY=2 HEALTHY=2 COMMIT=66d6544 POD_HTTP=PASS
12:58:04 SLOT blue READY=2 HEALTHY=2 COMMIT=1bf8322 POD_HTTP=PASS
12:58:14 SWITCH REQUEST blue
12:58:36 SWITCH VERIFIED elapsed_s=21.97
12:58:44 HTTP TOTAL=148 SUCCESS=148 FAILURE=0
12:58:44 RELEASE SWITCH SUCCESS active=blue
12:58:44 Archiving artifacts
12:58:44 Recording fingerprints
12:58:45 Slack 발송 성공
Finished: SUCCESS
```

### 연속 요청 재집계
원본 SAMPLE 148개를 직접 파싱한 결과: BASELINE 28, SWITCH 88, CANDIDATE 32. /health 74, /notices 74. 모두 HTTP 200 및 PASS. 첫 Blue health 표본 elapsed_s=20.522. 표본 측정은 후보 Ready/TG 확인 후 시작되므로 신규 후보 patch~Ready 구간의 연속 HTTP 측정은 하지 않았다. 전환 구간 관측 실패 0은 전체 장애·트래픽 무중단 보장과 구별한다.

### 최종 판정
자동 SCM 변경 → CI #25 → 하위 release 호출 → 신규 비활성 EKS 배포 → 실제 앱 검사 → ALB 전환 성공. ECR tag/digest 검증은 DEPLOY_SWITCH 코드의 선행 조건으로 성공 경로에서 수행되지만 상위 #25 원본 로그의 해시/OCI 라벨 출력은 별도 확보해야 한다. 이전 12:43 합성 실패 자동 롤백(21.69초 전환, 23.93초 복귀, 262/262)과 이번 정상 자동 배포(21.97초 전환, 148/148)는 서로 다른 시험이다. 두 시험을 합하면 관측 HTTP 410/410, 실패0 (별도 구간 합산). Slack 발송 성공은 채널 수신 캡처와 구분한다.

남은 공동 검증: 워커 장애 복구, HTTPS 리스너 전환에 맞춘 자동화 보완, Green 배치 정책 갱신, 시험 데이터 정리. 장애 시험 중 운영 자동 handoff 일시 중지 협의. 이번 자동 배포에는 실제 앱 기능 변경이나 DB 스키마 변경 없음.

## Slack 채널 수신 추가 증빙 (사용자 화면)

#smoke-alerts 채널에서 smoke-alerts-bot의 `[배포] 성공 | smoke-notice-jsp-release #4 | DEPLOY_SWITCH` 메시지가 12:58에 표시됨을 확인. 하위 빌드 번호는 #4로 확정. 앞선 #1/#2 실패 및 #3 롤백 성공 메시지도 확인. 원본 화면에는 관리 정보가 포함되어 공개 저장소에는 텍스트 발췌만 기록한다. 상위 CI #25 세부 콘솔은 여전히 별도 미확보.
