# Linux 서버·운영 메일

![이준호 · Linux 서버 · 운영 메일](../docs/images/role-server.svg)

**담당자 메일**　[dlwnsgh7789@gmail.com](mailto:dlwnsgh7789@gmail.com)　·　[프로젝트 홈](../README.md)　·　[요구사항](../docs/requirements/README.md)

기존 서버를 정비하고 AWS 이관의 비교 기준이 될 원본 목록과 운영 알림 수신 체계를 준비한다.

| 작업 위치 | 올릴 내용 |
| --- | --- |
| [configuration/](configuration/) | [Ansible](configuration/ansible/) · [SSH](configuration/ssh/) · [rsyslog](configuration/rsyslog/) · [web](configuration/web/) · [data](configuration/data/) · [메일](configuration/mail/) · [모니터링](configuration/monitoring/) · [슬랙 알림](configuration/slack/) · [VMware](configuration/vmware/) |
| [db/](db/) | 공지·자료실 DB `smoke_board` 스키마와 이관 대조 뷰 |
| [onprem-notice-jsp/](onprem-notice-jsp/) | 온프레미스 Tomcat 에 실제 배포한 임시 JSP 공지 앱 (팀 표준 앱은 [app/](../app/)) |
| [docs/](docs/) | [재구축 가이드](docs/1127-rebuild-guide.md) · [발표·보고서용 결과 요약](docs/1127-results-summary.md) · [운영 알림 슬랙 통합 (11/30)](docs/1130-slack-alerts-guide.md) |
| [backup/](backup/) | 백업 절차, 게시글 건수와 첨부파일 해시 대조 양식 |
| [mail/](mail/) | Postfix·Roundcube 운영 절차, 문의 메일·알림 경로 (11/30 운영 알림은 슬랙) |
| [WORKLOG.md](WORKLOG.md) · [verification/](verification/) · [logs/](logs/) · [evidence/](evidence/) | 작업일지 · 검증 기록 · 터미널 출력 사본 · 가린 캡처 |

## 현재 구축 현황 (12/03)

| 서버 | 구축 완료 (온프레미스에서 실행 확인) | 다음 |
| --- | --- | --- |
| mgmt | Ansible 3대 관리 · SSH 정책 · 중앙 로그 수신 · 백업 사본 03:00 · Prometheus/Grafana 3/3 UP · **Grafana 알림 4개 → 슬랙** (서버 다운·CPU·메모리 FIRING/RESOLVED 확인, 12/02 data 다운 시연) | 백업 복제를 부팅 후 보충 실행(systemd timer) · 미사용 연락처 정리 |
| web | Nginx → Tomcat(로컬 전용) 회사 사이트·공지 자료실 · NFS 첨부 · Postfix/Dovecot/Roundcube · 문의 → 메일 | 팀 표준 앱 `/health` 재확인 |
| data | LVM(첨부 5G·DB 4G·예비 10G) · NFS · MariaDB `boarddb` · 백업 02:00 + **결과 슬랙 알림** (11/27 메일 → 11/30 슬랙) · 복구 시험 | 실패 알림 시험 · VM 꺼짐 시 백업 보충(systemd timer) · RDS 복원 대조 |

```
사용자 → web: Nginx(80) ─ / ─────→ Tomcat(127.0.0.1:8080) 회사 사이트·공지
                         └ /webmail → Roundcube → Dovecot·Postfix (smoke.local)
                                         ├─ JDBC 3306 → data: MariaDB boarddb
                                         └─ NFS 2049  → data: /share/attach (LVM)
mgmt: Ansible · rsyslog(514 수신) · 백업 사본 · Prometheus(9100 수집) · Grafana
운영 알림 → 슬랙 #smoke-alerts (백업 ✅ · 서버 장애·부하 ✅ · 배포 ✅ · AWS 경보 ✅ · 비용 ⏳)
온프레미스 홈페이지 문의 → smoke@smoke.local (메일 ✅) · AWS 홈페이지 문의 → 슬랙 (12/02 ✅)
```

상세: [재구축 가이드](docs/1127-rebuild-guide.md) · [11/27 확인 기록](verification/1127-ops-check.md) · [11/30 슬랙 알림 가이드](docs/1130-slack-alerts-guide.md) · [11/30 확인 기록](verification/1130-slack-alert-check.md) · [12/02 확인 기록](verification/1202-ops-check.md) · [12/03 백업 보충 기록](verification/1203-backup-catchup-check.md) · [결과 요약](docs/1127-results-summary.md) · [백업](backup/README.md) · [메일·알림](mail/README.md)

**대표 결과** — 상세 설명은 [작업일지](WORKLOG.md)

| LVM 저장소 분리 | Ansible 3대 표준화 |
| --- | --- |
| ![LVM](evidence/2026-11-26/1126-12-data-lvm-mount-masked.png) | ![Ansible](evidence/2026-11-26/1126-11-ansible-common-playbook-masked.png) |
| **DB 이관 기준 (8건)** | **Tomcat → DB 연결** |
| ![smoke_board](evidence/2026-11-26/1126-13-mariadb-smoke-board-masked.png) | ![health](evidence/2026-11-26/1126-19-notice-health-ok-masked.png) |

서버 주소 대역은 네트워크 담당 확정안을 따르며, 공통 IP 설계표와의 차이는 [이슈 #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)에서 확정한다. 공개 자료의 관리 주소는 `MGMT_HOST`·`WEB_HOST`·`DATA_HOST` 로 표기한다.

## 작업 체크리스트

- [x] [공지 앱 인계표](../app/README.md)에 소스 위치·실행 버전·조회 경로를 적어 강찬영에게 전달한다.
- [x] 계정·SSH·로그를 정비하고 백업 시각, 원본 게시글 건수·대표 본문·첨부파일 해시를 [백업 폴더](backup/)에 정리한다.
- [ ] 최종 이관 전 쓰기 중지 시점을 맞추고 이우빈과 원본·대상 데이터를 대조한다.
- [x] 백업·서버 장애·배포·AWS 경보 알림 수신 확인 — 11/30 슬랙 `#smoke-alerts` 로 전환 ([확인 기록](verification/1130-slack-alert-check.md)). 보안 탐지(Snort)는 네트워크 파트 제외로 범위 밖
- [ ] 백업 실패 알림·AWS 비용 알림 수신 확인

[첫날 작업표와 파트 간 인계](../docs/delivery/README.md#첫날-작업표) · [시연 결과 기록](../docs/delivery/README.md#결과-기록표) · [작업 양식](../docs/templates/README.md) · [작업 이슈 열기](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/new?template=team-task.yml) · [인계 요청](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/new?template=handoff.yml)

## 팀 연동

이우빈에게 이관 기준 건수와 해시 목록을, 강찬영에게 앱 경로·Java/Tomcat 버전과 공지 검증 경로를 전달한다.
