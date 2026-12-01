# 11/30 운영 알림 슬랙 전환 확인 기록

[← 서버 파트](../README.md) · 구축 가이드 [1130-slack-alerts-guide.md](../docs/1130-slack-alerts-guide.md) · 출력 사본 [1130-terminal-transcript.md](../logs/1130-terminal-transcript.md) · 캡처 [evidence/2026-11-30](../evidence/2026-11-30/)

- 환경: 온프레미스 Rocky Linux mgmt·web·data (VMware NAT 임시 경로), mgmt Grafana v13.3.2 · Prometheus, 슬랙 워크스페이스 `smoke-team` 채널 `#smoke-alerts`
- 모두 2026-11-30(월) KST 에 직접 실행·관찰한 결과만 적는다. 관리 주소·웹훅 주소·계정 ID 는 적지 않는다.
- 구분: ✅ 실행 확인 · 🟡 일부 확인 · ⏳ 미실행

## 1. 슬랙 연결 (이준호)

| 확인 | 결과 |
| --- | --- |
| 앱 `smoke-alerts-bot` Incoming Webhook → `#smoke-alerts` | ✅ 10:29·10:32 `[시험] 슬랙 웹훅 연결 확인` 수신 |
| mgmt `/root/.slack_webhook` 저장 | ✅ `-rw------- root root`. 첫 `curl` 은 `curl: (3) URL rejected: Malformed input to a URL function` (파일 83바이트, 붙여 넣기로 섞인 `\r`) → `tr -d "\r \n"` 로 정리 후 10:39 `[시험] mgmt → 슬랙 연결 확인` 수신 |
| data `/root/.slack_webhook` 저장 | ✅ 아래 2번 백업 알림이 data 에서 전송됨 |

## 2. 백업 결과 알림 — 메일 → 슬랙 (SRV2·SRV4)

| 확인 | 결과 |
| --- | --- |
| 래퍼 템플릿 교체 (메일 블록 삭제, 슬랙·`logger` 추가), `jq` 설치 | ✅ `ansible-playbook backup.yml --limit data` |
| 직접 실행 | ✅ 10:52:39 슬랙 `[백업] data 성공` / `폴더: /backup/20261130-1052 (200K)` 수신 |
| 재실행·서버 로그·cron | ✅ 11:17 `rc=0`, `journalctl -t smoke-backup`: `data 성공 /backup/20261130-1117 200K`, `backup ok … size=200K`, cron `0 2 * * * /usr/local/bin/smoke-backup-notify.sh` — 캡처 01 |
| 실패 알림 (`[백업] data 실패` + 로그 10줄) | ⏳ 미시험 |
| 02:00 자동 실행분 | ⏳ 12/1 02:00 이후 확인 |

## 3. Grafana 장애·부하 알림 → 슬랙 (모니터링)

규칙 4개 `smoke > smoke-1m` (평가 1m) 등록 — 캡처 02, 설정 [grafana-alert-rules.md](../configuration/monitoring/grafana-alert-rules.md)

| 시험 | 방법 | 슬랙 수신 |
| --- | --- | --- |
| CPU 부하 (web) | `yes` 프로세스를 CPU 수만큼 300초 (캡처 03) | ✅ 11:45 `[FIRING:1] [부하] CPU 80% 초과 … web` `A=100, C=1` → 11:50 `[RESOLVED]` `A=1.91, C=0` (캡처 04) |
| 서버 다운 (data) | `systemctl stop node_exporter` 후 대기 → `start` | ✅ 12:06 `[FIRING:1] [장애] 서버 다운 … data` `A=0, C=1` → 12:21 `[RESOLVED]` `A=1, C=0` (캡처 05). 첫 시도는 멈추자마자 다시 켜서 알림 없음 |
| 메모리 (web) | 전체 7% 남기고 python 으로 채움, `timeout` 자동 해제 (캡처 06) | ✅ 12:31 `[FIRING:1] [부하] 메모리 90% 초과 … web` `A=91.88, C=1` → 12:36 `[RESOLVED]` `A=22.33, C=0` (캡처 07). 5초 시점 `free -m` 은 77% 로 아직 채우는 중이었음 |
| 디스크 80% | — | ⏳ 규칙 등록만 (DB·첨부 저장 영향 때문에 실제로 채우지 않음) |

## 4. AWS 경보 → 슬랙 (이우빈 · 이준호 협업)

| 확인 | 담당 | 결과 |
| --- | --- | --- |
| SNS 주제 `smoke-alerts` (서울) | 이준호 (이우빈이 만든 작업 계정) | ✅ ARN 리전 `ap-northeast-2` 확인 |
| Amazon Q Developer in chat applications 채널 구성 `smoke-alerts-slack` | 이준호 | ✅ 14:56 Amazon Q `Test Message … sent to SNS topic: smoke-alerts` 수신 |
| CloudWatch 경보 7개 `AlarmActions`·`OKActions` 연결 | 이우빈 | ✅ (이우빈 인계, Alarm History `Successfully executed action` 2건) |
| `smoke-alb-5xx` 강제 상태 변경 | 이우빈 | ✅ 15:04:32 ALARM · 15:04:47 OK 가 한 메시지(스레드)로 수신 (캡처 08, 계정 ID 지움). **실제 장애가 아닌 `set-alarm-state` 시험** |
| 비용 알림 (AWS Budgets `smoke-monthly-budget` $20) | 이우빈 · 이준호 | ⏳ 주제 정책에 `budgets`·`costalerts` 발행 허용 추가, 슬랙 수신 미확인 (Budgets 는 하루 최대 3회 갱신) |

## 5. 배포 알림 (참고, CI/CD 파트)

`#smoke-alerts` 에서 12:38 `[배포] 실패 … #1·#2 | ROLLBACK_TEST`, `[배포] 성공 … #3 | ROLLBACK VERIFIED`, 12:58 `[배포] 성공 … #4 | DEPLOY_SWITCH` 수신을 관찰했다. 구성·증빙은 강찬영 담당 (PR #41).

## 6. 진행률 판단

SRV4(운영 알림) 인수 조건은 [요구사항](../../docs/requirements/README.md) SRS-REQ-05 의 “Snort·백업·CloudWatch·Jenkins 알림의 **메일** 수신 기록”이다. 11/30 에 알림 경로를 슬랙으로 바꿨고 Snort 는 네트워크 파트 제외로 범위 밖이 되어, 현재 문구 그대로는 충족을 주장할 수 없다. 요구사항 문구 변경을 팀과 합의하기 전까지 SRV4 실행 근거(`verification`)는 등록하지 않는다 → 인계 이슈 참조.
