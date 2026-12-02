# 12/02 서버 파트 확인 기록 · 장애 감지 시연 · 백업 사본 확인 · AWS 문의 슬랙 · 부하 대응

작성: 이준호 (Linux 서버). 직접 실행·관찰한 것과 다른 팀원 보고를 구분한다. 캡처는 가린 사본만 [evidence/2026-12-02/](../evidence/2026-12-02/)에 있다.

| 구분 | 항목 | 결과 | 상태 |
| --- | --- | --- | --- |
| 실행 확인 (온프레미스) | §1 data 서버 다운 → 슬랙 장애·복구 알림 | FIRING 12:06 · RESOLVED 12:21 | ✅ |
| 실행 확인 (온프레미스) | §2 mgmt 백업 사본 해시 검사 | 파일 4개 모두 성공 | ✅ (사본이 11/27 것 → §3) |
| 발견 · 개선 필요 | §3 VM 을 꺼 둔 시간에 mgmt 03:00 복제가 건너뜀 | 최신 사본 11/27 11:20 | ⏳ 보충 실행 결과 확인 대기 |
| 실행 확인 (AWS 운영) | §4 홈페이지 문의 → 슬랙 | `[문의 #13]` 11:21 수신 | ✅ |
| 코드 + 운영 재시험 (CI/CD 담당 측정) | §5 1,000 VU 503 대응 (PR #63) | 503 4,618 → 0 | ✅ (측정: 강찬영) |

---

## 1. data 서버 다운 → 슬랙 장애 알림 (Grafana)

**목적** — 대시보드를 보고 있지 않아도 서버가 멈추면 팀 채널로 알림이 오는지 실제로 확인한다.

**방법** — 실제 VM 을 끄면 DB·첨부가 같이 멈추므로, data 서버의 수집기만 멈춰 Prometheus 가 `up{job="node"}=0` 으로 보게 했다. 규칙은 [11/30 재구성본](../configuration/monitoring/grafana-alert-rules.md)의 `[장애] 서버 다운` (1분 평가, 1분 지속).

```bash
# data 서버
sudo systemctl stop node_exporter
# 2~3분 기다린 뒤 슬랙 #smoke-alerts 확인 (바로 켜면 1분 조건 때문에 알림이 오지 않음)
sudo systemctl start node_exporter
```

**결과**
- 12:06 `[FIRING:1] [장애] 서버 다운` · `Value: A=0, C=1` · `grafana_folder = smoke`
- 12:21 `[RESOLVED] [장애] 서버 다운` · `Value: A=1, C=0`
- 수집기를 멈추자마자 다시 켠 첫 시도에서는 알림이 오지 않았다 → 1분 지속 조건이 잠깐 끊김을 걸러 내는 것으로 확인

**오류와 해결**
- mariadb 만 멈춘 시도에서는 알림이 없었다. 원인: 현재 규칙은 node_exporter 응답(`up`)만 보고 DB 서비스 상태는 보지 않는다. 서비스 중지 규칙(`--collector.systemd`)은 제안만 하고 만들지 않았다.

| 증빙 | 무엇을 증명하나 |
| --- | --- |
| [1202-data-node-exporter-stop-start-masked.png](../evidence/2026-12-02/1202-data-node-exporter-stop-start-masked.png) | data 서버에서 수집기를 멈추고 다시 켠 명령 |
| [1202-data-down-slack-firing-resolved-masked.png](../evidence/2026-12-02/1202-data-down-slack-firing-resolved-masked.png) | 슬랙에 장애 발생(12:06)과 복구(12:21) 알림이 순서대로 도착 (인스턴스 주소 가림) |

## 2. 장애 뒤 mgmt 백업 사본 확인

**목적** — data 서버가 멈춰도 mgmt 에 있는 사본으로 복구할 수 있는지 확인한다.

```bash
# mgmt (rocky). /backup/data 는 700 이라 글롭을 sudo 안에서 풀어야 함
B=/backup/data/$(sudo ls -1 /backup/data | tail -1); echo $B
sudo ls -l $B
sudo sh -c "cd $B && sha256sum -c SHA256SUMS"
sudo cat $B/migration_check.txt
```

**결과**
- 사본 `/backup/data/20261127-1120` — `attach.tar.gz`·`boarddb.sql.gz`·`attach-sha256.txt`·`migration_check.txt` **4개 모두 `성공`**
- 기준 건수: 게시글 14 · 첨부 1 · 문의 2 (본문·첨부 다이제스트 포함)

**오류와 해결**
- `ls /backup/data/2*` 가 빈 결과 → 글롭을 rocky 권한으로 풀어서 700 디렉터리를 못 읽은 것. `sudo ls` 결과로 경로를 만든 뒤 해결.

| 증빙 | 무엇을 증명하나 |
| --- | --- |
| [1202-mgmt-backup-copy-verify-masked.png](../evidence/2026-12-02/1202-mgmt-backup-copy-verify-masked.png) | mgmt 사본 해시 4개 성공과 기준 건수 |

## 3. 발견: VM 을 꺼 둔 시간에는 03:00 복제가 건너뜀

- §2 의 최신 사본이 **11/27 11:20** 이었다. data 의 02:00 백업과 mgmt 의 03:00 복제는 cron 이라, 야간에 실습 VM 을 꺼 두면 그날 실행이 없다 (cron 은 놓친 실행을 나중에 보충하지 않음).
- 조치(진행 중): mgmt rocky crontab 의 rsync 줄을 그대로 한 번 실행해 사본을 최신화 → **결과 아직 미확인**.
  ```bash
  eval "$(crontab -l | grep -m1 rsync | cut -d' ' -f6-)"
  ```
  root 로 실행하면 `Host key verification failed` (root known_hosts 에 data 키 없음) → rocky 로 실행한다.
- 개선 계획(미구현): 백업·복제를 systemd timer `Persistent=true` 로 바꿔 부팅 후 놓친 실행을 보충 → [backup.yml](../configuration/ansible/backup.yml) 수정 예정.

## 4. AWS 홈페이지 문의 → 슬랙 (운영 확인)

- 앱 수정: PR #57 (`SLACK_WEBHOOK_URL` 이 `https://hooks.slack.com/services/` 일 때만 전송, 실패해도 DB 접수 유지, 로그에 주소 미기록). Secret 주입·배포: 강찬영·이우빈 (#56). 웹훅 실제 값은 Kubernetes Secret 에만 있고 저장소에는 없다.
- 운영 주소에서 문의 1건 접수 → 화면 “문의가 접수되었습니다” + 11:21 슬랙 `[문의 #13] 서버 · 인프라 · 4세대 이준호` 수신.
- 문의 분야 칩이 3인 구성(서버 · 인프라 / 클라우드 이전 / CI/CD / 운영 · 기타)으로 배포된 것도 같은 화면에서 확인 (PR #58·#60).

| 증빙 | 무엇을 증명하나 |
| --- | --- |
| [1202-aws-contact-form-masked.png](../evidence/2026-12-02/1202-aws-contact-form-masked.png) | AWS 운영 사이트에서 문의 접수 성공 (이메일·연락처 가림) |
| [1202-aws-contact-slack-masked.png](../evidence/2026-12-02/1202-aws-contact-slack-masked.png) | 같은 문의가 팀 슬랙으로 도착 (이메일·연락처 가림) |

## 5. 1,000 VU 503 대응 (PR #63) — 서버 담당은 앱 수정, 측정은 CI/CD·AWS

- 원인 근거 (이우빈 보고): RDS `max_connections` 30, 1,000 VU 시점 연결 37, CPU 5.99% → 자원 포화가 아니라 **연결 한도 초과**.
- 앱 수정 (이준호): Redis 풀 포화는 그 요청만 DB 로, DB 는 HikariCP 풀 Pod 당 `DB_POOL_MAX` (기본 4, 6 Pod × 4 = 24 ≤ 30), `/health` 포함 DB 경로 8곳 모두 풀 경유·`finally` 반납, DB 오류는 주소·계정을 가린 요약으로 로그. squash merge `6622fd0`.
- 재시험 결과 (강찬영 측정, 원문: [cicd/verification/1202-performance-final.md](../../cicd/verification/1202-performance-final.md)): 동일 1,000 VU 에서 **HTTP 503 4,618 → 0**, 실패율 68.66% → 0.0109%, P95 1,550 → 200.73ms, Pod 당 DB 오류 로그 0. 이 수치는 서버 파트가 직접 잰 값이 아니다.
