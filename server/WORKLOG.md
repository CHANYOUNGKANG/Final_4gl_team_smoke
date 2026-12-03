# Linux 서버 작업일지 · 이준호

최신 항목이 맨 위. 항목마다 **확인한 결과(직접 실행·관찰한 것만) · 막힌 부분 · 다음 작업 · 증빙**을 남긴다. 캡처는 민감값(관리 주소·MAC·키)을 가린 사본만 [evidence/](evidence/)에 둔다. 🎤 표시는 발표 후보.

## 이정표 현황 (11/30 기준)

| 이정표 | 내용 | 구현 | 실행 확인 | 근거 |
| --- | --- | :---: | :---: | --- |
| SRV1 | SSH·로그 관리 | ✅ sshd 정책 · rsyslog 중앙 수집 ([ssh/](configuration/ssh/) · [rsyslog/](configuration/rsyslog/)) | ✅ 3대 `sshd -T`, root 접속 차단, mgmt 중앙 로그 | [확인 기록 §2·§3](verification/1127-ops-check.md#2-ssh-정책-srv1) |
| SRV2 | DB·파일 백업과 원본 목록 | ✅ [backup.yml](configuration/ansible/backup.yml) | ✅ 덤프·해시 목록·mgmt 사본·복구 시험 | [확인 기록 §6](verification/1127-ops-check.md#6-백업복구-srv2) |
| SRV3 | 공지 앱 빌드·실행 정보 | ✅ app/ (팀 표준 앱, PR #21) | ✅ 11/26 온프레미스 Tomcat 실행 (팀 표준 앱 `/health` 재확인 필요) | [검증 기록 §6](verification/1126-onprem-service-check.md#6-공지-앱-tomcat--mariadb-동작) |
| SRV4 | 운영 알림 메일 | ✅ Postfix·Dovecot·Roundcube ([mail/](configuration/mail/)) · 11/30 슬랙 알림 ([slack/](configuration/slack/)) | 🟡 문의 메일 ✅, 백업·서버 장애·배포·AWS 알림은 **슬랙**으로 수신 ✅. 인수 문구가 “메일 수신”이고 Snort 는 범위 밖이 되어, 요구사항 합의 전까지 실행 근거 미등록 | [11/27 §7·§8](verification/1127-ops-check.md#7-사내-메일-srv4) · [11/30 확인 기록](verification/1130-slack-alert-check.md) |

---

## 2026-12-03 (목) · 백업 누락 발견 → 보충 실행 · mgmt 사본 해시 검증

**확인한 결과** (직접 실행·관찰, 상세: [12/03 확인 기록](verification/1203-backup-catchup-check.md))
- mgmt 복제 수동 재실행 → 최신 사본 11/27 → `20261130-1117` 로 갱신 (복제 자체는 정상)
- data 보충 백업 → 슬랙 `[백업] data 성공` 09:43, `/backup/20261203-0943` (200K)
- mgmt 복제 후 `sha256sum -c` → `/backup/data/20261203-0943` 파일 4개 모두 `성공`

**막힌 부분**
- 확인한 것: 11/30 이후 12/03 보충 전까지 data 백업이 없었다. 원인: 실습 VM 을 밤에 꺼 두면 cron(02:00 백업·03:00 복제)이 실행되지 않고, cron 은 놓친 실행을 보충하지 않음
- 자동 보충(systemd timer `Persistent=true`)은 아직 미구현 — 계획만 있음

**다음 작업** — 이준호: `backup.yml` 을 systemd timer 로 전환·재배포 후 VM 재부팅으로 보충 실행 확인 / 이준호·이우빈: 오늘 사본으로 장애 대응 ④(Bastion → RDS 새 DB 복원 → `v_migration_check` 대조, 복원 시간 기록) / 진행률 변경 없음 (서버 7/8, SRV4 는 #45 합의 대기)

**증빙** — [evidence/2026-12-03/](evidence/2026-12-03/) 가린 사본 3장

---

## 2026-12-02 (수) · 장애 감지 시연 · mgmt 백업 사본 확인 · AWS 문의 슬랙 운영 확인 · PR #63 재시험 결과

**확인한 결과** (직접 실행·관찰, 상세: [12/02 확인 기록](verification/1202-ops-check.md))
- data 서버 `node_exporter` 중지 → 슬랙 `[FIRING:1] [장애] 서버 다운` 12:06, 재시작 → `[RESOLVED]` 12:21. 바로 켠 첫 시도는 1분 지속 조건 때문에 알림 없음 (오탐 방지 동작)
- mgmt 사본 `/backup/data/20261127-1120` 해시 4개 모두 `성공`, 기준 건수 게시글 14 · 첨부 1 · 문의 2
- AWS 운영 사이트 문의 → 화면 접수 성공 + 슬랙 `[문의 #13]` 11:21 수신 (PR #57, Secret·배포는 #56 강찬영·이우빈). 3인 구성 문의 분야 칩도 운영 화면에서 확인 (PR #58·#60)
- PR #63 병합 후 재시험 (강찬영 측정, 서버 파트 측정 아님): 동일 1,000 VU 503 **4,618 → 0**, P95 1,550 → 200.73ms ([원문](../cicd/verification/1202-performance-final.md))

**막힌 부분**
- 확인한 것: mgmt 최신 사본이 11/27 것. 추정 원인: 야간에 VM 을 꺼 두면 cron(02:00 백업, 03:00 복제)이 실행되지 않고 나중에 보충되지도 않음. crontab 의 rsync 를 rocky 로 직접 실행하도록 안내했으나 **결과 미확인**
- mariadb 만 멈추면 알림 없음 — 현재 규칙은 `up` 만 봄. 서비스 중지 규칙은 미구현

**다음 작업** — 이준호: rsync 보충 실행 결과 확인 → `backup.yml` 을 systemd timer `Persistent=true` 로 변경 / 이우빈·이준호: mgmt 백업을 Bastion 경유 RDS 에 복원해 건수·해시 대조 (장애 대응 ④) / 요구사항 문구(SRV4 메일 → 슬랙)는 #45 합의 전까지 진행률 미반영 (7/8 유지)

**증빙** — [evidence/2026-12-02/](evidence/2026-12-02/) 가린 사본 5장 · PR #57 · #58 · #60 · #63 · 이슈 #56

---

## 2026-12-02 (수) · PR #63 DB 풀 크기 확정 — 이우빈 AWS 확인값 반영 (코드만, 배포 전)

**이우빈 공유값** — RDS db.t3.micro `max_connections` 30 (Max_used 33, 한도 초과 거절 누적 2,500건), Blue/Green 각 2 Pod(HPA 없음, maxSurge 1) → 롤아웃 중 최대 6 Pod. 1,000 VU 시점 RDS 연결 37·CPU 5.99%, 전체 Pod 에서 `Too many connections`. 제안: `DB_POOL_MAX=4`.

**코드에서 확인한 것** (브랜치 `server/1202-db-redis-pool`)
- `DB_POOL_MAX`·`DB_POOL_WAIT_MS` 는 `kr.smoke.site.Db` 가 환경 변수로 읽음 (허용 범위 2~100, 250~30000ms)
- DB 를 쓰는 8곳(`/`, `/notices`, 상세, 다운로드, 글쓰기, 문의, `/health`, 검증 API)이 모두 `getConn()` → 풀을 거치고 `finally` 에서 반납. 스키마 확인도 빌린 연결을 그대로 씀 → Pod 당 연결은 `DB_POOL_MAX` 를 넘지 않음. H2(CI)만 풀 밖
- 운영 Probe(`render-notice-prod.py`): readiness `/health` 시간 제한 3초 > 풀 대기 2초, liveness 는 TCP → 풀이 붐벼도 Pod 재시작으로 번지지 않음

**바꾼 것** — 환경 변수를 빠뜨려도 한도를 넘지 않도록 풀 기본값 10 → **4** (6 × 4 = 24 ≤ 30, 관리·백업 접속 여유 6). 테스트·`app/README.md` 갱신

**다음 작업** — 강찬영: Blue/Green 에 `DB_POOL_MAX=4` 명시·배포 후 k6 300·1,000 VU 재시험 / 이우빈: 재시험 중 RDS 연결 수·거절 증가량 / 이준호: Pod 로그 `DB 오류` 건수 확인·값 조정

**증빙** — PR #63

---

## 2026-12-02 (수) · k6 1,000 VU 503 대응 — Redis 풀 포화 처리 · DB 커넥션 풀 (코드만, 배포 전)

**배경** (강찬영 k6 결과) — 300 VU 통과, 1,000 VU 에서 HTTP 503 4,618건 = CloudWatch Target 5XX. 서비스는 정상 복귀(Pod 재시작 0, Redis HIT 5/5).

**코드에서 확인한 원인 추정** — Redis 풀 `maxTotal=8`·`maxWait=100ms` 가 포화되면 `JedisExhaustedException` 을 Redis 장애로 보고 10초 동안 모든 요청을 DB 로 보냄 → DB 는 요청마다 `DriverManager` 로 새 연결(상한 없음) → RDS 연결 한도·지연 → `notice.jsp` DB 오류 시 503. (RDS `DatabaseConnections`·Pod 로그로 확정 필요)

**바꾼 것** (`app/`, 아직 실행·배포 안 함)
- Redis: 풀 포화는 그 요청만 DB 로(10초 차단 없음), 실제 연결 실패만 10초 차단. 풀 기본 32·대기 200ms (`REDIS_POOL_MAX`·`REDIS_POOL_WAIT_MS`)
- DB: HikariCP 커넥션 풀 `kr.smoke.site.Db` — Pod 당 기본 15개·대기 2초 (`DB_POOL_MAX`·`DB_POOL_WAIT_MS`), H2(CI)는 그대로
- `ensureSchema` 는 준비된 뒤 잠금 없이 통과 (요청마다 synchronized 진입 제거)
- 단위 테스트 5개 추가 (풀 포화·즉시 복귀·설정 범위·풀 기본값)

**추가 (CloudWatch·로그 공유 후)** — RDS 연결 최대 37·CPU 6%·여유 메모리 133MiB, Redis 연결 13·CPU 2%, 워커 CPU 13%. k6: 503 4,618 · 200 2,108. Pod 로그에 오류가 없던 이유는 `notice.jsp`·`index.jsp`·`view.jsp` 가 DB 오류를 **로그 없이** 503 으로만 처리했기 때문 → 주소·계정·IP 를 가린 오류 요약(`SiteUtil.safeError`)을 `application.log` 로 남기도록 수정. RDS 메모리가 작아 DB 풀 기본값 15 → 10.

**다음 작업** — 이우빈: RDS 인스턴스·`max_connections`, Blue+Green 최대 Pod 수 → `DB_POOL_MAX` 확정 / 강찬영: 병합·배포 후 같은 k6 시나리오(300·1,000 VU) 재시험 / 이준호: 재시험 결과로 값 조정·기록

---

## 2026-12-02 (수) · 홈페이지 3인 체제 반영 (네트워크 사업 문구 제거, 배포 전)

`app/` 홈페이지에서 네트워크 파트(망 분리·ASA·pfSense·IPsec·Snort·VLAN) 문구를 빼고 실제 구성으로 고침. 사업분야 “네 가지 → 세 가지 전문성”, 첫 타일을 서버 보안·운영 자동화로, 운영 알림은 슬랙으로, 인프라 구성도 왼쪽을 mgmt·web·data Linux 서버 구성으로, 문의 분야 “보안 네트워크 → 서버 · 보안”. 이관 기준값이 걸린 `app/sql/sample_data.sql` 은 손대지 않음. 구성도 SVG 는 로컬 브라우저로 그려 확인, 실제 사이트 반영은 배포 후.

---

## 2026-12-02 (수) · AWS 사이트 문의 → 슬랙 알림 (앱 수정, 배포 전)

**배경** — `notice.smokess.men`(EKS)에서 문의를 보내도 사내 메일함에 오지 않음. 메일 서버(Postfix)는 VMware NAT 뒤 온프레미스 web 이라 AWS → 온프레미스로 들어오는 길이 없음 (11/30 운영 알림을 슬랙으로 바꾼 것과 같은 이유). 앱은 메일 실패와 무관하게 문의를 DB 에 저장한다.

**바꾼 것** (`app/`, 코드만 · **아직 실행·배포 안 함**)
- `SLACK_WEBHOOK_URL` 환경 변수가 있으면 문의 접수 후 슬랙으로 `[문의 #번호] 분야 · 회사 이름 / 이메일 · 연락처 / 내용 200자` 전송. 비어 있으면 꺼짐 → 온프레미스는 지금처럼 메일만
- 입력값의 `<!channel>`·링크 문법은 `&lt;` 등으로 바꿔 글자로만 보이게, 웹훅은 `https://hooks.slack.com/services/` 만 허용, 실패해도 접수 유지·로그에 주소 미기록
- `SiteUtil` 순수 함수 4개와 단위 테스트 3개 추가 (로컬 `javac` 로 함수 동작 확인, Maven 테스트는 PR CI 결과로 확인)

**다음 작업**
- 이준호: 슬랙 비공개 채널 `#smoke-inquiry` + 웹훅 생성 → 이우빈에게 DM 전달
- 강찬영: 병합 후 이미지 빌드·블루그린 배포
- 이우빈: Secret `SLACK_WEBHOOK_URL` 을 Blue·Green 에 연결, Pod → `hooks.slack.com` 외부 통신(NAT) 확인
- 배포 후 이준호: 사이트 문의 → `#smoke-inquiry` 수신 확인·가린 캡처

---

## 2026-11-30 (월) · 운영 알림을 슬랙 한 채널로 통합 (백업 · Grafana 장애·부하 · AWS 경보)

**작업 목적** — 알림을 이준호 메일함이 아니라 팀 3명이 같이 보는 슬랙 `#smoke-alerts` 로 모은다. 메일 서버는 홈페이지 문의 전용. 순서·명령은 [구축 가이드](docs/1130-slack-alerts-guide.md), 설정은 [slack/](configuration/slack/README.md) · [Grafana 규칙](configuration/monitoring/grafana-alert-rules.md).

**실제로 확인한 결과** (온프레미스 운영 환경 + AWS 콘솔 · 상세 [확인 기록](verification/1130-slack-alert-check.md) · 출력 [logs](logs/1130-terminal-transcript.md) · 캡처 8장 [evidence/2026-11-30](evidence/2026-11-30/))
- 슬랙: 워크스페이스 `smoke-team`, 채널 `#smoke-alerts`, 앱 `smoke-alerts-bot` 웹훅 시험 수신. 웹훅은 mgmt·data `/root/.slack_webhook` (root 600)
- 백업: 래퍼를 메일 → 슬랙으로 교체해 Ansible 배포, 10:52 `[백업] data 성공` 수신, 11:17 `rc=0`·`journalctl -t smoke-backup` 기록·cron 02:00 확인
- Grafana 규칙 4개(서버 다운·디스크·CPU·메모리): web CPU 11:45 FIRING → 11:50 RESOLVED, data 수집기 중지 12:06 FIRING → 12:21 RESOLVED, web 메모리 12:31 FIRING(91.88%) → 12:36 RESOLVED
- AWS: SNS `smoke-alerts`(서울) + Amazon Q Developer 채널 구성, 14:56 테스트 메시지 수신. 이우빈이 경보 7개 연결 후 `smoke-alb-5xx` 강제 ALARM(15:04:32) → OK(15:04:47) 수신
- 배포: 강찬영 Jenkins 알림(#1~#4)이 같은 채널로 오는 것 관찰 (CI/CD 파트 증빙)

**구분** — 운영 환경 실행: 위 항목 모두. AWS 경보는 실제 장애가 아닌 강제 상태 변경 시험. 미실행: 백업 실패 알림, 02:00 자동 실행분의 슬랙 전송, 디스크 80% 규칙(등록만), AWS Budgets 알림 수신. `grafana-alert-rules.md` 는 화면 설정을 옮긴 `[재구성본]`.

**막힌 부분과 해결** — [가이드 §5](docs/1130-slack-alerts-guide.md#5-오류와-해결) 10건. 대표: 붙여 넣은 `\r` 로 `curl: (3) URL rejected`(→ `tr -d`), 수집기를 바로 켜서 알림 없음(→ 2~3분 유지), 코딩용 Amazon Q 콘솔로 들어가 “Region Unsupported”(→ `console.aws.amazon.com/chatbot/`), SNS 정책 Resource 에 꺾쇠 잔존(→ 삭제)

**결정** — 운영 알림 = 슬랙 `#smoke-alerts`, 메일 = 문의 전용. 웹훅은 출처별로 분리(온프레미스·Jenkins), AWS 는 웹훅 없이 SNS → Amazon Q. 11/27 SNS → SQS → 메일 설계는 대체(이슈 #29 갱신 필요). Jenkins 전용 CloudWatch 경보는 만들지 않음(배포 결과는 Jenkins 가 직접 알림).

**다음 작업**
- 이준호: 백업 실패 알림 시험 → 12/1 02:00 수신 확인 → Grafana 미사용 연락처 정리·디스크 규칙 분류 → 요구사항·구성도 문구 변경 PR (팀 합의 후)
- 이우빈: Budgets 비용 알림 수신 확인, 12월 예산 기준 협의
- 강찬영: (변경 없음) Jenkins 슬랙 알림 증빙 PR #41

**증빙** — [evidence/2026-11-30](evidence/2026-11-30/) · [확인 기록](verification/1130-slack-alert-check.md) · [출력 사본](logs/1130-terminal-transcript.md) · 이슈 #29 · CI/CD PR #41

---

## 2026-11-27 (금) · SSH·중앙 로그·저장소·백업·메일·모니터링 구축과 운영 알림

**작업 목적** — 비정상 접근 대응(SSH·로그), 데이터 보존(백업·복구·해시), 운영 알림(메일), 사전 감지(모니터링)를 온프레미스 3대에 갖춘다. 재구축 순서·명령은 [재구축 가이드](docs/1127-rebuild-guide.md), 발표용 요약은 [결과 요약](docs/1127-results-summary.md).

**실제로 확인한 결과** (온프레미스 운영 환경, VMware NAT 임시 경로 · 상세 [확인 기록](verification/1127-ops-check.md) · 출력 사본 [logs](logs/1127-terminal-transcript.md) · 캡처 30장 [evidence/2026-11-27](evidence/2026-11-27/))
- SSH: 3대 `permitrootlogin no`·`allowusers rocky`·`maxauthtries 3` (`sshd -T`). mgmt → web root 접속 `Permission denied`, 실패 기록이 mgmt 중앙 로그에 남음
- 중앙 로그: web·data → mgmt TCP 514, `/var/log/remote/<호스트>/` 에 시험 로그 각 1줄
- 저장소: 첨부 5G·DB 4G LVM, NFS 를 web 에 5.0G 마운트, fstab `nofail` 추가
- 앱·데이터: 첨부 업로드 해시 = 실제 파일 해시, 기준값 게시글 14 · 첨부 1 · 문의 6 (14:04 인계 수집)
- 백업: 덤프·기준값·첨부 해시·첨부 압축·SHA256SUMS 생성, mgmt 03:00 사본, 임시 DB 복구 대조 일치
- 백업 결과 메일: 래퍼 Ansible 배포 `changed=2 failed=0`, 직접 실행 `rc=0`, smoke@ 에 `[백업] data 성공` 수신 (16:20)
- 메일: Postfix `status=sent`, Dovecot 2.3.21, Roundcube 1.7.0 로그인·user1→user2, 홈페이지 문의 #7 → smoke@
- 모니터링: node_exporter 3대 → Prometheus `3 / 3 up` → Grafana (web, data 디스크별)

**구분** — 위 결과는 모두 온프레미스 실제 서버에서 실행했다. 다음은 코드·설정만 있고 실행 확인이 없다: 백업 실패 메일, 02:00 자동 실행분, SQS 알림 수신, Grafana 장애 알림. `[재구성본]` 설정 파일(ssh·rsyslog·monitoring·nginx 웹메일 블록)은 서버 원본 사본이 아니라 확인한 적용값으로 정리한 것이다.

**막힌 부분과 해결** — [재구축 가이드 §7](docs/1127-rebuild-guide.md#7-오류와-해결)에 14건 정리. 대표: `01-permitrootlogin.conf` 우선 적용(→ 삭제), sudo rsync known_hosts(→ `UserKnownHostsFile`), Roundcube 로그인(→ `%Ln`), NFS 대기로 부팅 정지(→ `nofail`·켜는 순서), 템플릿 누락(→ 생성 후 재실행)

**결정** — 운영 알림 메일함은 `smoke@smoke.local` 하나로 통일. AWS 알림은 VPN 전까지 SNS → SQS → mgmt 수신 (강찬영 PR #23 은 SNS 발행으로 수정, `RawMessageDelivery=false`)

**다음 작업**
- 이준호: 팀 표준 앱 `/health` 재확인 → Grafana 장애 알림·`/health` 감시 → 백업 실패 메일 시험 → 플레이북 원본 사본 교체
- 이우빈: SNS 토픽·SQS·온프레미스 수신 전용 최소 권한 (이슈 #29) · RDS·S3 복원 후 이준호와 기준값 대조
- 강찬영: PR #23 SNS 발행 시험 메시지 → smoke@ 수신 확인

**증빙** — [evidence/2026-11-27](evidence/2026-11-27/) · [확인 기록](verification/1127-ops-check.md) · [출력 사본](logs/1127-terminal-transcript.md) · PR #21 · CI/CD PR #23 · 이슈 #11

---

## 2026-11-27 (금) · 팀 표준 앱을 온프레미스 검증 앱으로 교체 (app/ PR)

**결정** — 강찬영과 합의: 온프레미스에서 운영·검증한 회사 사이트 + 공지·자료실(JSP, `boarddb`)을 팀 표준으로 삼고 그대로 이관한다. 이전 레퍼런스 앱(Spring Boot, `smoke_board`)은 `app-reference/` 로 보존.

**온프레미스에서 실제로 확인한 결과 (이 앱 기준)**
- web: Tomcat 10.1 에 ROOT.war 배포, Nginx(80) → Tomcat(127.0.0.1:8080), `health.jsp?db=1` 응답 `{"status":"UP","db":"UP",…}`
- 공지 작성 + 첨부 업로드 → DB `board_file.sha256` 과 NFS 실제 파일 `sha256sum` 일치 (1건)
- 백업 복구 테스트: 덤프를 임시 DB 에 복원해 게시글·첨부·문의 건수와 본문 해시 앞 16자리가 원본과 같음, 첨부 해시 OK
- 인계 수집(14:04): 게시글 14 · 첨부 1 · 문의 6, `v_migration_check` 본문·첨부 해시 기록 (값은 인계 자료에만, 원본 데이터는 저장소에 올리지 않음)

**이번 PR 에서 바꾼 것**
- CI/CD 규격 추가: `/health`(status·db·storage·app·version·color·commit), `/version`, `/notices`, 검증 API `POST 201 → GET 200 → DELETE 204 → 404`, `X-Check-Token`, 검증 글 `is_check=1` 은 공개 목록·상세(404)·대조 뷰에서 제외
- DB 설정을 `DB_HOST`/`DB_PASSWORD` 방식으로도 받고, 설정이 없으면 H2 메모리 DB 로 기동 (CI 격리 검증)
- 소스 기본값에 있던 실제 DB 주소·비밀번호 제거, 빌드 결과 `target/notice.war`, Java 17
- `app/sql/schema.sql` 에 `is_check`·`sha256`·`v_migration_check`(검증 글 제외) 포함, 예시 데이터에서 실제 파일 없는 첨부 행 제거
- PR 검사(app-build)를 Tomcat 10.1 컨테이너 기동 방식으로 변경

**확인 범위 (이 세션)**
- `SiteUtil` 단위 테스트와 같은 내용을 javac 로 직접 돌려 전부 통과, JSP 스크립틀릿 11개를 서블릿 API 스텁에 대고 컴파일 오류 없음
- Maven 저장소 접속이 막힌 환경이라 `mvn package`·Tomcat 기동 검사는 PR 검사(app-build)와 Jenkins 에서 확인 필요

**다음 작업**
- 강찬영: PR 리뷰, Jenkins 빌드·검증, Docker 이미지 H2/환경 변수 정리
- 이우빈: RDS 스키마를 `app/sql/schema.sql`(boarddb) 기준으로 적용
- 이준호: 머지된 WAR 로 온프레미스 교체 확인, 인계 자료 재전달, 이관 후 대조표 작성

## 2026-11-26 (목) · 온프레미스 서버 3대 구축 · DB·NFS·Tomcat 3-Tier 연결

**작업 목적** — 고객사(해든정밀) 공지·자료실의 온프레미스 원본 환경을 만든다. 이 환경의 게시글 건수·본문 해시·첨부 해시가 AWS 이관의 비교 기준이 된다 (NFR-03).

**구축 환경**

| 서버 | 역할 | VMware 네트워크 | vCPU·RAM | 디스크 |
| --- | --- | --- | --- | --- |
| mgmt | 관리·Ansible·(예정) 로그·모니터링 | VMnet2 (VLAN 20) + 임시 NAT | 2 · 4GB (그림 02) | NVMe 30GB(OS) + SCSI 20GB |
| web | Nginx·Tomcat·공지 앱·(예정) 메일 | VMnet3 (VLAN 30) + 임시 NAT | 캡처 없음 | NVMe 30GB(OS) |
| data | MariaDB·NFS·LVM | VMnet4 (VLAN 40) + 임시 NAT | 캡처 없음 | NVMe 30GB(OS) + SCSI 10GB ×2 (lsblk 확인) |

- OS: Rocky Linux 10.3 minimal (설치 화면 기준) · 템플릿 1대 설치 → `/etc/machine-id` 비우고 SSH 호스트 키 삭제 → 스냅샷 → 전체 복제 3대
- 서버 주소는 네트워크 담당 확정안(VLAN 20/30/40, 게이트웨이 `.254`)을 따랐다. `docs/architecture/ip-plan.md`와 다른 점은 [이슈 #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)에서 확정 대기. GNS3 연동 전이라 패키지 설치·서버 간 통신은 VMware NAT 임시 어댑터로 했다.
- 확인한 버전: OpenJDK 21.0.13.1 (Red_Hat-21.0.13.1.2-1) · Tomcat 10.1.61 · MariaDB Connector/J 3.3.2 · MariaDB 는 dnf 기본 패키지(버전 출력 캡처 없음 → 다음에 `SELECT VERSION()` 기록)

### 1) VM 생성·복제

**그림 01. OS 디스크 30GB (NVMe)**

![OS 디스크](evidence/2026-11-26/1126-01-vm-os-disk-30g-masked.png)

- 확인할 부분: 최대 디스크 30GB. OS 디스크는 NVMe, 데이터 디스크는 나중에 SCSI 로 추가해 분리했다.

**그림 02. 관리 서버 VM 설정 — VMnet2 (Host-only)**

![VM 설정](evidence/2026-11-26/1126-02-vm-settings-vmnet2-masked.png)

- 확인할 부분: Network Adapter = Custom VMnet2, Hard Disk NVMe 30GB + SCSI 20GB, Memory 4GB.

### 2) 기본 설정 · SSH 키 · Ansible

```bash
# 3대: 연결 프로필 재생성 (복제본에 템플릿의 ens160·"유선 연결 1" 프로필이 남아 있었음)
sudo nmcli con delete <UUID>                    # 깨진 한글 이름은 UUID 로 지움
sudo nmcli con add type ethernet ifname <장치> con-name <장치> ipv4.method manual \
  ipv4.addresses <서버주소>/24 ipv4.gateway <게이트웨이 .254> ipv4.dns 8.8.8.8 \
  ipv6.method disabled connection.autoconnect yes
sudo nmcli con add type ethernet ifname <NAT장치> con-name nat ipv4.method auto ipv4.route-metric 50
sudo timedatectl set-timezone Asia/Seoul
sudo dnf -y update && sudo dnf -y install epel-release chrony vim bash-completion tar rsync wget net-tools bind-utils lsof
sudo systemctl enable --now chronyd firewalld

# mgmt (rocky)
ssh-keygen -t ed25519 -C "rocky@mgmt"
ssh-copy-id rocky@WEB_HOST && ssh-copy-id rocky@DATA_HOST
sudo dnf -y install ansible-core
cd ~/ansible && ansible all -m ping && ansible-playbook common.yml
```
설정 파일: [ansible.cfg](configuration/ansible/ansible.cfg) · [inventory.example.ini](configuration/ansible/inventory.example.ini) · [common.yml](configuration/ansible/common.yml)

**그림 11. 🎤 Ansible 공통 설정 플레이북 — 3대 failed=0**

![Ansible 플레이북](evidence/2026-11-26/1126-11-ansible-common-playbook-masked.png)

- 확인할 부분: PLAY RECAP 에서 data·mgmt·web 모두 ok=6, failed=0. 손으로 한 기본 설정을 코드로 표준화(멘토 의견 반영).
- 발표 활용: “서버 표준화 자동화” 장

### 3) data 서버 — LVM · NFS · MariaDB

```bash
sudo pvcreate /dev/sda && sudo vgcreate vg_data /dev/sda
sudo lvcreate -n lv_share -L 5G vg_data && sudo lvcreate -n lv_db -L 4G vg_data   # 1G 여유
sudo mkfs.xfs /dev/vg_data/lv_share && sudo mkfs.xfs /dev/vg_data/lv_db
# fstab 2줄 추가 → mount -a → restorecon -Rv /share /var/lib/mysql
sudo dnf -y install nfs-utils
sudo groupadd -g 1500 smokefile && sudo useradd -u 1500 -g 1500 -s /sbin/nologin -M smokefile
sudo mkdir -p /share/attach && sudo chown 1500:1500 /share/attach
sudo systemctl enable --now nfs-server && sudo exportfs -rv
sudo firewall-cmd --permanent --add-service={nfs,mysql} && sudo firewall-cmd --reload
sudo dnf -y install mariadb-server && sudo systemctl enable --now mariadb
sudo mysql_secure_installation            # unix_socket 전환 n, root 비밀번호 설정, 익명·원격 root·test DB 제거
sudo mysql -u root -p < smoke_board.sql   # ../db/smoke_board.sql (비밀번호 자리는 실행 때만 바꿈)
```
설정 파일: [fstab.example](configuration/data/fstab.example) · [exports.example](configuration/data/exports.example) · [mariadb-smoke.cnf](configuration/data/mariadb-smoke.cnf) · DB [smoke_board.sql](db/smoke_board.sql)

**그림 12. 🎤 데이터 서버 저장소 — LVM 으로 첨부·DB 볼륨 분리**

![LVM](evidence/2026-11-26/1126-12-data-lvm-mount-masked.png)

- 확인할 부분: sda 10G → lv_share 5G(`/share`, NFS 첨부) · lv_db 4G(`/var/lib/mysql`). sdb 10G 는 비워 둠 → 디스크 부족 시 `vgextend` + `lvextend -r` 무중단 확장 시연용.

**그림 13. 🎤 MariaDB `smoke_board` — 분류별 샘플 8건, 이관 대조 뷰**

![smoke_board](evidence/2026-11-26/1126-13-mariadb-smoke-board-masked.png)

- 확인할 부분: 분류 4종 각 2건, `v_migration_check` notice_count=8, content_digest 값 생성, file_digest NULL(첨부 0건).

### 4) web 서버 — Java · Tomcat · NFS 마운트 · 공지 앱

```bash
sudo dnf -y install java-21-openjdk-devel
sudo useradd -r -m -d /opt/tomcat -s /sbin/nologin tomcat
curl -O https://archive.apache.org/dist/tomcat/tomcat-10/v10.1.61/bin/apache-tomcat-10.1.61.tar.gz
sudo tar xzf apache-tomcat-10.1.61.tar.gz -C /opt/tomcat --strip-components=1
curl -O https://repo1.maven.org/maven2/org/mariadb/jdbc/mariadb-java-client/3.3.2/mariadb-java-client-3.3.2.jar
sudo mv mariadb-java-client-3.3.2.jar /opt/tomcat/lib/ && sudo chown -R tomcat:tomcat /opt/tomcat
# /etc/tomcat-smoke.env (600) · /etc/systemd/system/tomcat.service → systemctl enable --now tomcat
sudo dnf -y install nfs-utils && sudo mkdir -p /var/smoke/attach    # fstab 1줄 → mount -a
sudo cp ~/notice.war /opt/tomcat/webapps/ && sudo chown tomcat:tomcat /opt/tomcat/webapps/notice.war
sudo dnf -y install nginx                 # 설치만 완료, 프록시 설정 적용은 다음 작업
```
설정 파일: [tomcat.service](configuration/web/tomcat.service) · [tomcat-smoke.env.example](configuration/web/tomcat-smoke.env.example) · [fstab.example](configuration/web/fstab.example) · [nginx-smoke.conf](configuration/web/nginx-smoke.conf) · 앱 [onprem-notice-jsp/](onprem-notice-jsp/)

**그림 14. Java 21 · Tomcat 10.1.61 · JDBC 드라이버 설치**

![Tomcat 설치](evidence/2026-11-26/1126-14-web-java-tomcat-install-masked.png)

- 확인할 부분: `openjdk version "21.0.13.1"`, Tomcat·JDBC 다운로드 100%. 마지막 `ls` 거부는 `/opt/tomcat` 이 tomcat 전용 홈(700)이라서 정상 (`sudo ls` 로 확인).

**그림 15. 🎤 web 서버에 data 서버 첨부 폴더 NFS 마운트**

![NFS 마운트](evidence/2026-11-26/1126-15-web-nfs-mount-masked.png)

- 확인할 부분: `DATA_HOST:/share/attach 5.0G → /var/smoke/attach`. 주소는 가린 사본.

**그림 19. 🎤 공지 앱 상태 확인 — Tomcat → MariaDB 연결**

![health](evidence/2026-11-26/1126-19-notice-health-ok-masked.png)

- 확인할 부분: `health.jsp` → `OK notices=8`, 목록 HTML 의 글 링크 8개. 웹 → DB 3-Tier 동작 근거 (SRV3 실행 근거).
- 원본 캡처 윗줄에 키 값이 보여 잘라 낸 사본.

### 5) 오류와 해결 (트러블슈팅)

| # | 증상 | 원인 | 해결 | 그림 |
| --- | --- | --- | --- | --- |
| T1 | 복제 중 “A file with that name already exists” | 복제본을 템플릿과 같은 폴더에 만듦 | VM 마다 폴더 분리(smoke-mgmt/web/data) | 04 |
| T2 | 복제본 실행 후 원본이 “scoreboard file establishment failed” | 같은 폴더의 `.scoreboard`·`.lck` 잠금 충돌 | 폴더 분리, 잠금 파일 정리 | 05 |
| T3 | 🎤 디스크·NAT 어댑터 추가 후 설치 화면 / PXE 부팅 | BIOS 부팅 순서가 새 SCSI 디스크·랜카드로 바뀜 | ISO 자동 연결 해제 + NVMe 우선 부팅 지정(BIOS 화면 또는 [.vmx](configuration/vmware/vmx-boot-order.txt)) 후 정상 부팅 | 03 · 03b |
| T4 | `nmcli` “unknown connection 'ens36'” | 복제본에 템플릿 프로필(ens160·“유선 연결 1”)이 남음 | UUID 로 삭제 후 실제 장치 이름으로 재생성 | 06 |
| T5 | 🎤 ping 응답 중복·지연 증가, SSH 끊김 | GNS3 에 VM 노드와 VMnet Cloud 를 동시에 연결 → L2 루프 | VM 노드 삭제, VLAN 마다 Cloud(VMnet + UDP 터널) + 허브 1개 | 07 · 08 · 09 |
| T6 | 관리 VLAN 만 SSH 불가 | 실습 PC VMnet 어댑터 주소가 상대 장비 주소(.1)와 충돌 | 실습 PC 어댑터를 `.200` 으로 옮기도록 조치 (적용 결과 캡처 없음) | — |
| T7 | `community.general.timezone` 모듈 없음 | ansible-core 기본에 미포함 | `command: timedatectl` 로 대체 | 10 |
| T8 | DB 접속 115 → 1045 → Tomcat `host=DATA_NAT` | 방화벽 미개방 → 계정 비밀번호 불일치 → env 자리표시자 | mysql 서비스 허용 → `ALTER USER` → env 수정·재시작 | 16 · 17 · 18 |

![T3 설치 화면](evidence/2026-11-26/1126-03-trouble-installer-after-clone-masked.png)
![T3 PXE](evidence/2026-11-26/1126-03b-trouble-pxe-boot-masked.png)
![T1](evidence/2026-11-26/1126-04-trouble-clone-file-exists-masked.png)
![T2](evidence/2026-11-26/1126-05-trouble-scoreboard-lock-masked.png)
![T4](evidence/2026-11-26/1126-06-trouble-nmcli-old-profile-masked.png)
![T5 ping 중복](evidence/2026-11-26/1126-07-trouble-l2-loop-ping-dup-masked.png)
![T5 이중 경로](evidence/2026-11-26/1126-08-trouble-gns3-vm-node-double-path-masked.png)
![T5 수정 후](evidence/2026-11-26/1126-09-gns3-cloud-hub-udp-fixed-masked.png)
![T7](evidence/2026-11-26/1126-10-trouble-ansible-collection-masked.png)
![T8 115](evidence/2026-11-26/1126-16-trouble-mysql-115-masked.png)
![T8 1045](evidence/2026-11-26/1126-17-trouble-mysql-1045-masked.png)
![T8 dbtest](evidence/2026-11-26/1126-18-trouble-dbtest-placeholder-host-masked.png)

**막힌 부분 · 미해결**
- GNS3 UDP 터널 연동 후 게이트웨이(`.254`) 응답 미확인 → 강민서 측 SVI·HSRP·트렁크(Po1) 확인 필요. VLAN 간 통신은 아직 없음.
- 온프레미스 앱이 팀 표준 [app/](../app/)(Spring Boot, Java 17)이 아니라 임시 JSP 앱이다. 이관 기준을 같게 하려면 온프레미스도 app/ WAR 로 맞추는 것이 좋다 → 이슈 #11 에서 결정.
- MariaDB 문자셋 정렬(`utf8mb4_unicode_ci`) 서버 설정 적용 여부와 `SELECT VERSION()` 결과 미기록.

**다음 작업**
1. Nginx 프록시 적용 → Tomcat 8080 을 127.0.0.1 전용으로, 방화벽 http 만 허용 → 브라우저에서 글쓰기·첨부·다운로드 확인
2. 첨부 업로드 후 `v_migration_check` file_count·file_digest 기록 (SRV2·AWS3 기준값)
3. mgmt: sshd 정책(`PermitRootLogin no`, 키 인증) · rsyslog 중앙 수집 (SRV1)
4. mysqldump + 첨부 sha256 목록 백업 스크립트 (SRV2) → 이우빈에게 이관 기준 전달
5. 메일 서버 (SRV4) · 모니터링 (Prometheus·Grafana)

**증빙** — [검증 기록](verification/1126-onprem-service-check.md) · [evidence/2026-11-26](evidence/2026-11-26/) (가린 사본 20장) · 이슈 #11
