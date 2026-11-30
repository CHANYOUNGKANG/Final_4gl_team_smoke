# 슬랙 운영 알림 연결 (11/30)

운영 알림은 슬랙 워크스페이스 `smoke-team` 의 **`#smoke-alerts`** 한 채널로 모은다. 사내 메일(`smoke@smoke.local`)은 홈페이지 **문의 전용**으로 쓴다.

| 출처 | 보내는 방법 | 담당 | 비밀값 위치 (저장소 밖) |
| --- | --- | --- | --- |
| 온프레미스 백업 (data) | 래퍼 스크립트 → Incoming Webhook | 이준호 | data `/root/.slack_webhook` (root 600) |
| 온프레미스 장애·부하 (mgmt Grafana) | Grafana 연락처 지점(Slack) → Incoming Webhook | 이준호 | Grafana 연락처 지점 설정 (DB 저장) |
| 배포·롤백 (Jenkins) | Jenkins 파이프라인 → Incoming Webhook | 강찬영 | Jenkins Credentials (Secret text) |
| AWS 경보 (CloudWatch) | 경보 → SNS `smoke-alerts`(서울) → Amazon Q Developer in chat applications | 이우빈 · 이준호 | 웹훅 없음 (AWS 콘솔 설정) |

> 웹훅 주소는 `https://hooks.slack.com/services/…` 형태이며, 아는 사람은 누구나 채널에 글을 쓸 수 있다. 코드·커밋·이슈·로그·캡처·PPT 에 넣지 않고 `SLACK_WEBHOOK_URL` 이름으로만 적는다. 노출되면 Slack 앱 설정 **Incoming Webhooks → Remove → Add New Webhook** 으로 교체한다. 출처마다 웹훅을 따로 만들어 하나가 새도 그것만 교체한다.

## 1. 슬랙 쪽 준비 (워크스페이스 관리자 1회)

1. 워크스페이스 `smoke-team` 생성 → 채널 `#smoke-alerts` 생성 → 팀원 3명 초대
2. https://api.slack.com/apps → **Create New App → From scratch** → 이름 `smoke-alerts-bot`, 워크스페이스 `smoke-team`
3. **Incoming Webhooks → On → Add New Webhook to Workspace → `#smoke-alerts` → 허용**
4. 출처별로 웹훅을 만든다 (온프레미스용, Jenkins용). Jenkins용은 슬랙 DM 으로 전달하고 받은 쪽이 저장하면 DM 을 지운다.
5. 앱 **Basic Information** 화면의 Verification Token·Signing Secret 도 비밀값이다. 캡처하지 않는다.

## 2. 서버에 웹훅 저장 (mgmt·data 각각)

화면에 주소가 찍히지 않게 `read -s` 로 받고, Windows 에서 붙여 넣을 때 섞이는 `\r`·공백을 지운다.

```bash
sudo sh -c 'umask 077; read -rs U; printf "%s" "$U" | tr -d "\r \n" > /root/.slack_webhook'
#   ↑ 웹훅 주소를 붙여 넣고 Enter (화면에 안 보임)
sudo wc -c /root/.slack_webhook       # 81 근처 (줄바꿈 없음)
sudo ls -l /root/.slack_webhook       # -rw------- root root
curl -sS -H "Content-Type: application/json" \
  -d '{"text":"[시험] mgmt → 슬랙 연결 확인"}' "$(sudo cat /root/.slack_webhook)"; echo   # ok
```

예시 파일: [slack_webhook.example](slack_webhook.example) (가짜 값)

## 3. 백업 알림

[ansible/templates/smoke-backup-notify.sh.j2](../ansible/templates/smoke-backup-notify.sh.j2) 를 [backup.yml](../ansible/backup.yml) 로 배포한다. 성공은 3줄(결과·시간·폴더와 크기), 실패는 실행 로그 마지막 10줄을 붙인다. 슬랙 전송에 실패해도 백업 종료 코드는 바뀌지 않고 `logger -t smoke-backup` 로 서버 로그(→ mgmt 중앙 로그)에 남는다.

## 4. Grafana 장애·부하 알림

[monitoring/grafana-alert-rules.md](../monitoring/grafana-alert-rules.md)

## 5. AWS 경보 (참고 · 콘솔 설정)

1. SNS 주제 `smoke-alerts` (서울 `ap-northeast-2`, 표준, 암호화 끔)
2. https://console.aws.amazon.com/chatbot/ (**Amazon Q Developer in chat applications**, 코딩 도우미 Amazon Q Developer 콘솔과 다름) → Slack 클라이언트 구성 → 워크스페이스 `smoke-team` 허용
3. 슬랙 `#smoke-alerts` 에서 `/invite @Amazon Q`
4. 새 채널 구성 `smoke-alerts-slack` — 채널(목록에 없으면 프라이빗 + 채널 ID), 역할 템플릿 **알림 권한**, 가드레일 `ReadOnlyAccess`, 알림 리전 서울 · 주제 `smoke-alerts`
5. **테스트 메시지 전송** → 채널 수신 확인 (도착까지 몇 분 걸린 적 있음)
6. 이우빈: 경보 7개의 `AlarmActions`·`OKActions` 에 주제 ARN(`SNS_TOPIC_ARN`) 연결
7. 비용 알림용으로 주제 액세스 정책에 `budgets.amazonaws.com`·`costalerts.amazonaws.com` 의 `SNS:Publish` 허용을 추가한다. `Resource` 는 위 기본 구문과 같은 주제 ARN (`arn:aws:sns:ap-northeast-2:AWS_ACCOUNT_ID:smoke-alerts`).

Amazon Q 메시지 제목에는 계정 ID 가 항상 들어간다. 캡처는 계정 ID 를 지운 사본만 쓴다.
