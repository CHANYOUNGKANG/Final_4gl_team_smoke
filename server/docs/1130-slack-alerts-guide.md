# 운영 알림 슬랙 통합 — 구축 가이드 (11/30)

[← 서버 파트](../README.md) · 확인 기록 [1130-slack-alert-check.md](../verification/1130-slack-alert-check.md) · 이전 구축 [1127-rebuild-guide.md](1127-rebuild-guide.md)

## 1. 목적

- 백업 결과를 메일함(이준호만 봄)이 아니라 **팀 3명이 같이 보는 채널**로 받는다.
- 대시보드를 누가 보고 있지 않아도 서버 다운·디스크·CPU·메모리 이상을 **먼저 알린다** (프로젝트 출발점이 디스크 부족 장애).
- 온프레미스·배포·AWS 알림을 **한 채널** `#smoke-alerts` 에 모은다. 메일 서버는 홈페이지 문의 수신 전용으로 남긴다.
- 11/27 계획(CloudWatch·Jenkins → SNS → SQS → mgmt 가 꺼내 메일로)은 VPN 이 없어 AWS → 사내로 들어오는 연결이 안 되기 때문이었다. 슬랙은 양쪽 모두 **밖으로 나가는 HTTPS** 만 쓰므로 NAT 환경에서도 그대로 된다.

## 2. 구성

```
data  smoke-backup-notify.sh ─┐ (웹훅, /root/.slack_webhook)
mgmt  Grafana Alerting ───────┤ (웹훅, Grafana 연락처 지점)
Jenkins (강찬영) ─────────────┤ (웹훅, Jenkins Credentials)       ─→ 슬랙 smoke-team #smoke-alerts
CloudWatch 경보 7개 (이우빈) → SNS smoke-alerts(서울) → Amazon Q Developer ─┘
AWS Budgets (이우빈) ────────→ SNS smoke-alerts ──────────────────────────┘ (수신 확인 대기)
홈페이지 문의 → Postfix → smoke@smoke.local (메일, 그대로)
```

| 구성 요소 | 버전·값 |
| --- | --- |
| 서버 | Rocky Linux 3대 (mgmt·web·data), Ansible 은 mgmt `~/ansible` |
| 모니터링 | node_exporter 3대 → Prometheus → Grafana v13.3.2 (mgmt) |
| 추가 패키지 | data `jq` (슬랙 JSON 생성), `curl` 기본 설치 |
| 슬랙 | 워크스페이스 `smoke-team`, 채널 `#smoke-alerts`, 앱 `smoke-alerts-bot`(Incoming Webhooks), `Amazon Q`(AWS) |
| AWS | SNS `smoke-alerts`(ap-northeast-2), Amazon Q Developer in chat applications 채널 구성 `smoke-alerts-slack` |

## 3. 구축 순서

1. **슬랙 준비** — 워크스페이스·채널·앱·웹훅 ([slack/README.md §1](../configuration/slack/README.md#1-슬랙-쪽-준비-워크스페이스-관리자-1회))
2. **웹훅 저장** — mgmt·data `/root/.slack_webhook` (root 600), `curl` 로 `ok` 확인 (§2)
3. **백업 래퍼 교체** — 메일 블록 삭제 → 슬랙·`logger` 추가 ([템플릿](../configuration/ansible/templates/smoke-backup-notify.sh.j2)), `backup.yml` 패키지에 `jq`
   ```bash
   cd ~/ansible && ansible-playbook backup.yml --limit data                 # mgmt
   sudo bash -n /usr/local/bin/smoke-backup-notify.sh && echo 문법OK        # data
   sudo /usr/local/bin/smoke-backup-notify.sh; echo "rc=$?"
   sudo journalctl -t smoke-backup -n 3 --no-pager
   ```
4. **Grafana** — 연락처 지점(Slack) → 규칙 4개, 첫 규칙을 만든 뒤 **더 보기 → 복제** 로 나머지 3개 ([grafana-alert-rules.md](../configuration/monitoring/grafana-alert-rules.md))
5. **시험** — 서버 다운·CPU·메모리 (같은 문서 “시험 방법”)
6. **AWS 연동** — SNS 주제 → Amazon Q 채널 구성 → 테스트 메시지 → 이우빈이 경보 7개 연결 → `set-alarm-state` ALARM/OK ([slack/README.md §5](../configuration/slack/README.md#5-aws-경보-참고--콘솔-설정))

## 4. 검증 명령과 기대 결과

| 확인 | 명령·화면 | 기대 |
| --- | --- | --- |
| 웹훅 파일 | `sudo wc -c /root/.slack_webhook; sudo ls -l …` | 81 근처, `-rw------- root root` |
| 웹훅 전송 | `curl … "$(sudo cat /root/.slack_webhook)"` | `ok` + 채널 메시지 |
| 백업 | 래퍼 실행 | `rc=0`, 슬랙 `[백업] data 성공` 3줄, `journalctl -t smoke-backup` 기록 |
| 규칙 | Grafana 알림 규칙 → 미리 보기 | 3대 모두 일반(Normal) |
| 서버 다운 | node_exporter 중지 2~3분 | `[FIRING:1] [장애] 서버 다운`, 켜면 `[RESOLVED]` |
| AWS | Amazon Q 테스트 메시지 / 경보 강제 상태 | `Test Message`, ALARM → OK |

## 5. 오류와 해결

| # | 증상 | 원인 | 해결 |
| --- | --- | --- | --- |
| 1 | 슬랙 앱 `+` 메뉴에 워크스페이스 만들기가 없음 | 데스크톱 앱 메뉴 차이 | 브라우저에서 slack.com 의 새 워크스페이스 만들기 |
| 2 | `cat > /root/.slack_webhook` 후 반응 없음 | 표준 입력 대기 | 붙여 넣기 → Enter → Ctrl+D. 이후 화면에 안 찍히는 `read -rs` 방식으로 변경 |
| 3 | `curl: (3) URL rejected: Malformed input to a URL function` | 붙여 넣은 줄 끝 `\r` (83바이트) | `tr -d "\r \n"` 로 다시 저장 |
| 4 | 캡처에 앱 Verification Token·웹훅 주소가 보임 | 설정 화면 캡처 | 해당 캡처는 저장소·PPT 에 쓰지 않음. 웹훅은 노출 시 Remove → Add 로 교체 |
| 5 | node_exporter 를 멈췄는데 알림 없음 | 바로 다시 켬 (평가 1m + 대기 1m) | 2~3분 꺼 둔 채 FIRING 확인 후 켬 |
| 6 | 메모리 시험 직후 77% | 아직 채우는 중 / 90% 미만 | 수 분 뒤 91.88% 도달, 유지 시간은 `timeout 600` 권장 |
| 7 | Amazon Q Developer 콘솔 “Region Unsupported” | 코딩 도우미 Amazon Q 콘솔로 들어감 | 슬랙 연동은 `console.aws.amazon.com/chatbot/` (in chat applications) |
| 8 | 채널 목록에 `smoke-alerts` 없음 | 봇 미초대·목록 지연 | `/invite @Amazon Q`, 프라이빗 + 채널 ID 입력 |
| 9 | 테스트 메시지 “발송함”인데 바로 안 옴 | 전달 지연 | 몇 분 뒤 도착 (14:56) |
| 10 | SNS 정책 `AllowCostAlerts` 의 Resource 에 `<…>` 가 남음 | 자리표시자 꺾쇠를 지우지 않음 | 꺾쇠 삭제 후 저장, 첫 구문 Resource 와 같아야 함 |

## 6. 발표·보고서용 요약

- **핵심 성과** — 백업·서버 다운·CPU·메모리·배포·AWS 경보를 슬랙 한 채널로 통합, 발생(FIRING/ALARM)과 복구(RESOLVED/OK)를 모두 실제로 받아 확인
- **기술적 특징** — 비밀값(웹훅)은 서버 root 전용 파일·Grafana·Jenkins Credentials 에만, 출처별 웹훅 분리로 노출 시 개별 교체 / 잠깐 튀는 값은 대기 기간으로 거름 / 슬랙 실패해도 백업 결과 코드는 유지하고 서버 로그에 기록 / AWS 쪽은 코드 없이 SNS → Amazon Q
- **검증 방식** — 실제 서비스를 망가뜨리지 않는 시험: 수집기만 중지(서버 다운 재현), `timeout` 으로 자동 해제되는 부하, AWS 는 `set-alarm-state` 강제 상태 변경

## 7. 연동·인계

| 대상 | 내용 |
| --- | --- |
| 이우빈 | 경보 7개 SNS 연결 완료. Budgets 알림 슬랙 수신 확인 대기, 12월 예산 기준(크레딧 잔액 기준) 협의 |
| 강찬영 | Jenkins → 슬랙 배포 알림 운영 중 (PR #41). 웹훅은 Jenkins Credentials |
| 팀 전체 | 요구사항 SRS-REQ-05·README 구성도의 “SNS → SQS → 메일” 문구를 슬랙 구조로 바꾸는 합의 (인계 이슈) |

## 8. 남은 작업

- 백업 실패 알림 시험 (`chmod -x` 로 일부러 실패 → `[백업] data 실패` + 로그) 후 원복
- 12/1 02:00 자동 실행분 슬랙 수신 확인
- Grafana 미사용 연락처 `smoke-slack` 정리, 디스크 규칙 이름 `[경고]` 여부 결정
- Grafana 슬랙 제목에서 `instance`(주소) 대신 서버 이름만 나오게 제목 템플릿 설정
- AWS Budgets 비용 알림 슬랙 수신 증빙
