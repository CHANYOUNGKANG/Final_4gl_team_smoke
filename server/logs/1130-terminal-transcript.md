# 11/30 터미널 출력 사본 (가림 처리)

캡처에서 옮겨 적은 출력이다. 웹훅 주소·관리 주소는 지우고 `…` 또는 변수명으로 바꿨다. [확인 기록](../verification/1130-slack-alert-check.md)

## mgmt — 웹훅 파일 확인과 첫 전송 실패

```text
[rocky@mgmt ~]$ sudo wc -l /root/.slack_webhook
1 /root/.slack_webhook
[rocky@mgmt ~]$ sudo cut -c1-34 /root/.slack_webhook
https://hooks.slack.com/services/T
[rocky@mgmt ~]$ sudo ls -l /root/.slack_webhook
-rw-------. 1 root root 83 11월 30 10:36 /root/.slack_webhook
[rocky@mgmt ~]$ curl -sS -H "Content-Type: application/json" \
  -d '{"text":"[시험] mgmt → 슬랙 연결 확인"}' "$(sudo cat /root/.slack_webhook)"
curl: (3) URL rejected: Malformed input to a URL function
```

원인: 붙여 넣기로 줄 끝에 `\r` 이 섞임 (URL 81자 + `\r` + `\n` = 83바이트). `$(...)` 는 끝의 `\n` 만 지운다.
해결: `tr -d "\r \n"` 로 다시 저장 → 같은 `curl` 이 `ok`, 슬랙 10:39 수신.

## data — 백업 래퍼 실행·서버 로그·cron (캡처 01)

```text
[rocky@data ~]$ sudo /usr/local/bin/smoke-backup-notify.sh; echo "rc=$?"
rc=0
[rocky@data ~]$ sudo journalctl -t smoke-backup -n 3 --no-pager
11월 30 11:17:07 data.smoke.local smoke-backup[7400]: data 성공 /backup/20261130-1117 200K
11월 30 11:17:36 data.smoke.local smoke-backup[7616]: backup ok /backup/20261130-1117 size=200K
11월 30 11:17:36 data.smoke.local smoke-backup[7624]: data 성공 /backup/20261130-1117 200K
[rocky@data ~]$ sudo crontab -l
#Ansible: smoke-backup
0 2 * * * /usr/local/bin/smoke-backup-notify.sh
```

## web — CPU 부하 (캡처 03)

```text
[rocky@web ~]$ for i in $(seq $(nproc)); do timeout 300 yes > /dev/null & done
[1] 3693
[2] 3694
```

## web — 메모리 채우기 (캡처 06)

```text
[rocky@web ~]$ free -m
               total        used        free      shared  buff/cache   available
Mem:            3622         823        2644          17         385        2798
Swap:           3071           0        3071
2545MB 채움
[rocky@web ~]$ timeout 420 python3 -c "import time; b=b'x'*(${N}*1024*1024); time.sleep(600)" &
[1] 11838
               total        used        free      shared  buff/cache   available
Mem:            3622        2776         691          17         385         845
Swap:           3071           0        3071
```

5초 시점 사용률 약 77% (채우는 중). 이후 Grafana 측정값 91.88% 로 FIRING (12:31).

## data — 서버 다운 시험

```text
[rocky@data ~]$ sudo systemctl stop node_exporter
[rocky@data ~]$ sudo systemctl start node_exporter      # 첫 시도: 바로 켜서 알림 없음
```

두 번째 시도는 멈춘 뒤 슬랙 FIRING(12:06) 을 확인하고 다시 켰다 → RESOLVED(12:21).
