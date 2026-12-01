# Grafana 알림 규칙 → 슬랙 (11/30) `[재구성본]`

mgmt Grafana(v13.3.2) 화면에서 만든 설정을 확인한 값으로 정리한 것이다. Grafana 에서 내보낸 원본 파일이 아니다. 데이터 소스는 같은 mgmt 의 Prometheus (node_exporter 3대, `job="node"`, 라벨 `server=mgmt|web|data`).

## 연락처 지점 (Contact point)

| 항목 | 값 |
| --- | --- |
| 종류 | Slack (Incoming Webhook, 온프레미스용 웹훅) |
| Webhook URL | `SLACK_WEBHOOK_URL` — Grafana 설정에만 입력, 저장소·캡처에 남기지 않음 |
| 연결 | 각 규칙의 **알림 설정 → 연락처 지점** 에서 직접 선택 (규칙 4개 모두 같은 연락처) |

> 11/30 시험에서 실제로 알림을 보낸 연락처는 규칙에 연결된 슬랙 연락처였다. 별도로 만들어 둔 `smoke-slack` 연락처는 `Unused` 로 표시되어 정리 대상이다.

## 폴더·평가 그룹

- 폴더 `smoke` · 평가 그룹 `smoke-1m` (평가 간격 1m)
- 요약(Summary)에는 IP 대신 `{{ $labels.server }}` 를 써서 메시지에 서버 이름이 나오게 했다. 기본 Slack 제목에는 `instance`(접속 주소)가 들어가므로 캡처 때 가린다.

## 규칙 4개

| 이름 | 쿼리 (PromQL) | 조건 | 대기 | 요약 |
| --- | --- | --- | --- | --- |
| `[장애] 서버 다운` | `up{job="node"}` | 아래 `1` | 1m | `{{ $labels.server }} 서버 응답 없음` |
| `[장애] 디스크 80% 초과` | `100 * (1 - node_filesystem_avail_bytes{fstype!~"tmpfs\|overlay"} / node_filesystem_size_bytes{fstype!~"tmpfs\|overlay"})` | 위 `80` | 5m | `{{ $labels.server }} {{ $labels.mountpoint }} 디스크 80% 초과` |
| `[부하] CPU 80% 초과` | `100 - (avg by (instance, server) (rate(node_cpu_seconds_total{mode="idle"}[1m])) * 100)` | 위 `80` | 2m | `{{ $labels.server }} CPU 80% 초과` |
| `[부하] 메모리 90% 초과` | `100 * (1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)` | 위 `90` | 5m | `{{ $labels.server }} 메모리 90% 초과` |

(표 안의 `\|` 는 표 구분용. 실제 쿼리는 `tmpfs|overlay`)

분류 기준 — **장애**: 지금 서비스가 멈춤 · **경고**: 두면 장애가 됨(디스크는 저절로 줄지 않음) · **부하**: 일시적으로 바쁨. 디스크 규칙 이름은 화면상 아직 `[장애]` 이며 `[경고]` 로 바꿀지 팀 확인 중이다.

## 알림이 오기까지 걸리는 시간

평가 1분 + 대기 기간 + 묶음 전송 약 30초. 서버 다운은 멈추고 **2~3분 동안 계속 꺼져 있어야** 온다. 멈추자마자 다시 켜면 알림이 오지 않는다 (11/30 첫 시험에서 확인).

## 시험 방법

```bash
# 서버 다운 (data) — FIRING 이 온 뒤에 다시 켠다
sudo systemctl stop node_exporter ; systemctl is-active node_exporter   # inactive
sudo systemctl start node_exporter

# CPU (web) — 5분 뒤 자동 종료
for i in $(seq $(nproc)); do timeout 300 yes > /dev/null & done

# 메모리 (web) — 전체의 7% 만 남기고 채움, 자동 해제. data(DB)·mgmt(Grafana)에서는 하지 않는다
N=$(awk '/MemTotal/{t=$2} /MemAvailable/{a=$2} END{print int((a - t*0.07)/1024)}' /proc/meminfo)
timeout 600 python3 -c "import time; b=b'x'*(${N}*1024*1024); time.sleep(900)" &
# 끝난 뒤
systemctl is-active nginx tomcat postfix dovecot
sudo journalctl -k --since "20 min ago" | grep -i oom    # 없어야 정상
```

디스크 규칙은 실제로 채우면 DB·첨부 저장에 영향을 주므로 시험하지 않았다 (규칙 등록만).
