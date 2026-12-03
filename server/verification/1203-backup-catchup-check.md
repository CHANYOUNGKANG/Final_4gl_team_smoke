# 12/03 백업 누락 확인과 보충 실행 · mgmt 사본 해시 검증

작성: 이준호 (Linux 서버). 직접 실행·관찰한 것만 적는다. 캡처는 가린 사본만 [evidence/2026-12-03/](../evidence/2026-12-03/)에 있다.

| 구분 | 항목 | 결과 | 상태 |
| --- | --- | --- | --- |
| 실행 확인 (온프레미스) | §1 mgmt 복제를 수동으로 다시 실행 | 최신 사본 11/27 → **11/30 11:17** 로 갱신 | ✅ (복제 동작 정상) |
| 발견 | §1 data 의 백업 자체가 11/30 이후 없음 | VM 을 꺼 둔 밤에는 02:00 백업·03:00 복제가 실행되지 않음 | ⚠️ 원인 확인 |
| 실행 확인 (온프레미스) | §2 data 백업 보충 실행 | 슬랙 `[백업] data 성공` 09:43, `/backup/20261203-0943` (200K) | ✅ |
| 실행 확인 (온프레미스) | §3 mgmt 복제 후 해시 검사 | `/backup/data/20261203-0943` 파일 4개 모두 `성공` | ✅ |
| 미구현 | §4 부팅 후 놓친 실행 자동 보충 | systemd timer `Persistent=true` 전환 계획 | ⏳ |

---

## 1. mgmt 복제 재실행 → 사본은 갱신됐지만 백업 자체가 멈춰 있음

12/02 장애 시연 때 mgmt 최신 사본이 11/27 것이었다 ([12/02 확인 기록](1202-ops-check.md) §3). rocky crontab 의 rsync 줄을 그대로 한 번 실행했다.

```bash
# mgmt (rocky) — root 로 실행하면 root known_hosts 에 data 키가 없어 Host key verification failed
eval "$(crontab -l | grep -m1 rsync | cut -d' ' -f6-)"
B=/backup/data/$(sudo ls -1 /backup/data | tail -1); echo $B     # /backup/data 는 700 → 글롭을 sudo 안에서 풀어야 함
```

**결과** — `/backup/data/20261130-1117`. 복제는 오류 없이 끝났고 사본이 11/27 → 11/30 으로 갱신됐다.

**판단** — 오늘(12/03)인데 가장 최근 백업이 11/30 이다. data 의 02:00 백업도 실습 VM 을 꺼 둔 밤에는 실행되지 않았다. cron 은 놓친 실행을 나중에 보충하지 않는다.

| 증빙 | 무엇을 증명하나 |
| --- | --- |
| [1203-01-mgmt-copy-stale-masked.png](../evidence/2026-12-03/1203-01-mgmt-copy-stale-masked.png) | 복제 재실행 후 최신 사본이 11/30 11:17 — 12/01~12/02 백업이 없었음 |

## 2. data 백업 보충 실행

```bash
# data
sudo /usr/local/bin/smoke-backup-notify.sh
```

**결과** — 슬랙 `#smoke-alerts` 에 `[백업] data 성공 · 시간 2026-12-03 09:43:22 · 폴더 /backup/20261203-0943 (200K)` 도착. 11/30 에 배포한 백업 래퍼([smoke-backup-notify.sh.j2](../configuration/ansible/templates/smoke-backup-notify.sh.j2))가 그대로 동작했다.

| 증빙 | 무엇을 증명하나 |
| --- | --- |
| [1203-02-slack-backup-catchup-masked.png](../evidence/2026-12-03/1203-02-slack-backup-catchup-masked.png) | 보충 백업 성공과 폴더 이름이 슬랙으로 통보됨 |

## 3. mgmt 복제 후 해시 검사

```bash
# mgmt (rocky)
eval "$(crontab -l | grep -m1 rsync | cut -d' ' -f6-)"
B=/backup/data/$(sudo ls -1 /backup/data | tail -1); echo $B
sudo sh -c "cd $B && sha256sum -c SHA256SUMS"
```

**결과** — `/backup/data/20261203-0943` · `attach.tar.gz`·`boarddb.sql.gz`·`attach-sha256.txt`·`migration_check.txt` 모두 `성공`. data 에서 만든 백업과 mgmt 사본이 같은 파일이다.

| 증빙 | 무엇을 증명하나 |
| --- | --- |
| [1203-03-mgmt-hash-verify-masked.png](../evidence/2026-12-03/1203-03-mgmt-hash-verify-masked.png) | 12/03 사본의 해시 4개 모두 일치 |

## 4. 남은 개선 (미구현)

- **문제** — 실습 VM 은 밤에 꺼 두는 일이 많아 cron(02:00 백업, 03:00 복제)이 건너뛴다. 이번에는 수동 보충으로 맞췄지만 자동으로 보충되지는 않는다.
- **계획** — [backup.yml](../configuration/ansible/backup.yml) 의 cron 을 systemd timer(`OnCalendar` + `Persistent=true`)로 바꿔 부팅 후 놓친 실행을 한 번 보충한다. 복제는 백업 뒤에 돌도록 순서를 유지한다. 코드는 아직 작성하지 않았다.
- **장애 대응 ④ (AWS 복구)** — 오늘 사본(`20261203-0943`)을 Bastion 으로 보내 RDS 새 DB 에 복원하고 `v_migration_check` 로 대조하는 시험은 이우빈과 함께 진행 예정이다. 실행 전이다.
