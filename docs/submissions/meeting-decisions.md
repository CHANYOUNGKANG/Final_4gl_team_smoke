# 제출 회의록 및 의사결정 · 공개용 기록

[제출 자료 목록](README.md) · [기존 날짜별 작업일지](../daily/)

제출 ZIP의 11/26~12/03 회의록 6개에서 최종 프로젝트에 연결되는 기술 의사결정 및 실제 확인 범위를 선별 정리했다. 원본은 사후 작성 또는 재평가 기록을 포함한다. 회의 참석·발언·출석을 독립적으로 확인한 기록으로 해석하지 않으며, 당시 팀 구성·연락처·관리 주소·미확정 범위는 공개용 정리에서 제외했다. 기존 일지 및 증빙은 변경하지 않는다.

## DAY1 · 11/26 — 구축 기반 및 표준화

- Linux VM 3대, Ansible 공통 설정, LVM/NFS·MariaDB/Tomcat. 당시 게시글 8건 조회 확인.
- EKS Managed Node Group 2대 구축 보고, 배포 권한 인계 진행.
- Jenkins·Maven·Docker·ECR·Ansible 초기 자동화 Build #8 성공. 실제 업무 앱 CI와 구분.
- 두 프라이빗 앱 서브넷, IAM Role 및 제한 RBAC, Poll SCM, Git SHA/ECR digest 추적을 설계 기준으로 채택.
- VM 복제 후 PXE 부팅 실패는 부팅 순서 수정, DB 연결 실패는 방화벽·계정·환경 설정 확인으로 해결. Jenkins 원격 검사 조건 보완 후 Ansible ok=6/failed=0.
- Hadolint의 Dockerfile.dockerignore 오인식은 검사 대상 수정 필요로 기록.

[당일 작업일지](../daily/1126.md)

## DAY2 · 11/27 — 표준 앱 및 이관

- 표준 업무 앱을 JSP 기반 공지 앱으로 통일: Java 17, Tomcat 10.1, notice.war. 기존 레퍼런스 앱은 분리 보존.
- RDS·EFS·S3 이관 전후 건수와 SHA-256 대조, 공유 첨부 RWX와 UID/GID 1500 기준.
- 운영 Blue 유지 및 후보 Green 검증·별도 승인 이후 트래픽 전환 원칙.
- 원격 root 로그인 설정 우선순위, rsync 호스트 키, Dovecot 사용자 형식, NFS 부팅 의존성을 확인하고 수정.
- Port-forward·PVC 관련 최소 RBAC 범위를 확인. Secret 직접 조회 금지 유지.
- 당시 실제 Green patch 이후 결과 및 최신 SCM 자동 실행은 미확인으로 기록. 정적 시험을 실제 업무 무중단 검증과 구분.

[당일 회의록 재평가 기록](../daily/1127-meeting.md) · [이관 증빙](../../aws/migration/1127-source-and-target-evidence.md)

## DAY3 · 11/30 — 실제 업무 배포와 캐시 후보

- 실제 JSP SCM 자동 빌드, 교차 Pod 업무 기능 검사, ALB 전환·자동 복귀, Slack 통합.
- Redis Cache-Aside, TTL 60초 및 RDS Fallback을 비활성 후보 슬롯에서 검증. 캐시 HIT 100/100 확인, 운영 Blue 유지.
- CloudFront/OAC, EFS→S3 동기화 시험, 별도 RDS PITR·S3 버전 복구, CloudWatch 경보 및 대시보드.
- Slack 403은 Credentials 기반 재시험으로 HTTP 200 및 수신 확인; 후보 환경 변수 누락은 보완 후 전환·복귀 성공.
- Redis 시험은 임시 권한 협조 후 TLS PONG 확인, 시험 Pod 및 임시 exec 권한 정리. 정식 성능 비교·운영 전환·HTTPS는 당시 후속 과제.

[일지](../daily/1130.md) · [Redis 검증](../../cicd/verification/1130-redis-live-candidate.md)

## DAY4 · 12/01 — HTTPS 인계 및 워커 재분산

- HTTPS 443 대응, Ansible/Jenkins VERIFY, SSH 터널 접속 및 Slack 확인. 읽기 전용 검증과 실제 전환을 구분.
- 워커 교체 Ready 38초, 기존 노드 제외 95초, HTTP 294/294 관측. 기존 Pod 편중 확인 후 슬롯별 재분산, PDB/Descheduler 검증.
- 배포와 재분산 충돌을 막기 위한 lock·suspend·idle 확인·복원 절차 제안(당시 미구현).
- 잘못된 도메인 검사로 TLS 오류 발생, 올바른 서비스 도메인으로 정상 검증. 빈 ARN 인자 오류는 리소스 조회 후 재시도.
- Jenkins 외부 접속 실패 원인 미확정, SSH local forwarding으로 관리 접속 확보. 실제 배포 역할 RBAC/443 권한 후속 검증 필요.

[일지](../daily/1201.md) · [HTTPS 인계](../../cicd/verification/1201-https-handoff.md) · [워커 검증](../../aws/operations/1201-worker-and-descheduler.md)

## DAY5 · 12/02 — 고부하 장애 개선

- 실제 HTTPS 전환·복귀 3개 시험 합계 698/698, Descheduler guard 중지 및 원상복원 확인.
- 초기 1,000 VU HTTP 503 4,618건, 약 12초 자동 중단. DB 연결 한도 문제와 기존 연결 처리 구조를 분석. Redis 풀 포화 자체는 가설.
- PR #63: Redis 풀 8→32, 포화와 실제 오류 분리, HikariCP, 개선 버전 Pod당 DB 최대 4개. CI #50 25/25, 신규 이미지 배포.
- 배포 직후 Redis 설정 누락 발견. 환경 변수 및 Secret 참조 복구 후 MISS 1/HIT 9, 10/10 HTTP 200.
- 300 VU CPU 500m/1,000m 비교 후 500m 복원. 초기 응답 지연 원인은 미확정.
- 동일 1,000 VU 재시험 503 0건, P95 1,550→200.73ms, 60초 통과. 1,500 VU 통과, 2,000 VU 응답 미수신 636건으로 자동 중단.
- 서버 수집기 장애·복구 Slack 확인, 백업 사본 4개 해시 일치. DB 서비스 감시·최신 사본 보충·예약 실행 확인은 당시 남은 범위.

[일지](../daily/1202.md) · [배포 검증](../../cicd/verification/1202-final-release.md) · [성능 검증](../../cicd/verification/1202-performance-final.md)

## DAY6 · 12/03 — 백업 보충과 발표 범위

- VM 종료 때문에 야간 백업/복제가 누락된 상황에서 복제만 다시 실행하면 원본에 없는 백업은 생성되지 않음을 확인.
- 원본 백업을 수동 보충하고 09:43:22 Slack 성공 알림 확인, 관리 서버에 복제 후 DB 덤프·첨부 압축·첨부 해시·이관 대조 파일 총 4개 해시 일치. 해당 사본의 신규 RDS 복원 및 야간 예약 성공 여부는 별도 시험 범위.
- 운영 알림은 공동 발표에 통합하고, 부하 시험 제안·실행·분석·배포·재검증(강찬영), 코드 개선(이준호), AWS 지표와 DB 한도 확인(이우빈)을 구분.
- PR #70 AWS 발표 자료 및 #72 서버 백업 보충 근거 병합, #71 CI/CD 발표 자료는 당시 열린 상태.
- 회의록의 일정 전달 내용은 12/07 수업 종료까지 제출, 12/08 오전 발표이며 기존 WBS와 차이가 있음을 기록했다.

[일지](../daily/1203.md) · [서버 백업 보충 검증](../../server/verification/1203-backup-catchup-check.md) · [AWS 발표 검토](../../aws/operations/1203-presentation-review.md)

---

각 날짜의 미확인·계획은 해당 시점의 기록이며 현재 실패나 미수행을 의미하지 않는다. 이 문서의 목적은 설계 의도와 문제 해결의 변화를 보존하는 것이며, 최종 결과 및 공식 점수의 변경이 아니다.
