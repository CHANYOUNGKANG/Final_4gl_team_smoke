# Redis / RDS fallback 추가 검토

## 실제 확인 (11/30)
- ElastiCache smoke-redis Redis OSS 7.1.0 cache.t3.micro 단일 노드 Available, cluster mode off, at-rest encryption 및 TLS required. AUTH 사용, data subnet group 및 Redis SG 선택.
- EKS notice 일회성 Pod에서 TLS+AUTH PING PONG, SET NX EX60 OK, GET 일치, TTL52, DEL1, GET nil. Pod 삭제 완료. SG 실제 source 검증 별도.
- 개인 IAM 사용자 EKS SecretAdmin 접근으로 기존 smoke-redis-secret REDIS_PASSWORD patch 성공. 토큰 일치와 실제 app 접속은 아직 미검증. 비밀 및 내부 endpoint는 저장하지 않는다. 임시 권한 회수 필요.

## 코드 제안 (서버 담당 검토용 draft)
- 공개 무필터 1페이지에 Cache-Aside + generation CAS invalidation. /health Redis 의존하지 않음. TTL 60초, RDS 원본. 기본 OFF.
- 실제 Redis TLS/AUTH와 H2를 별도 Docker network에서 사용하는 PR 통합 시험. 실제 RDS는 기존 MariaDB job 및 운영 검증으로 별도.
- 운영에서 Redis가 내려가면 cache retry cooldown 동안 RDS 직접 읽기. RDS 용량 초과 또는 DB 자체 장애까지 방어하는 것은 아님.

## 안전한 인계 / 배포 순서
1. 서버 담당 app 변경 승인, AWS 담당 SG source 및 Terraform drift 확인. Jenkins NOTICE_AUTO_DEPLOY=false 일시 설정, 기존 실행/큐 없음 확인. 현재 운영 슬롯을 재조회. draft를 임의 병합하지 않음.
2. 승인 후 main 병합 → CI/ECR 성공. 기존 runtime contract 유지한 OFF 이미지의 후보 rollout 및 기능 시험. 필요시 승인된 정상 release. 활성화 전 양쪽 슬롯 모두 같은 무효화 계약 지원 여부 확인(구버전/직접 SQL 쓰기 시 TTL stale).
3. Redis 실제 config는 운영 환경에서만 전달: REDIS_ENABLED=true, REDIS_HOST=primary DNS, REDIS_PORT=6379, REDIS_PASSWORD=secretKeyRef name smoke-redis-secret key REDIS_PASSWORD, optional=false. 비활성 후보에만, 공유 lock과 ALB weight guard/리소스 버전 검증, dry run 뒤 rollout. 기존 release는 후보 템플릿 유지하므로 두 슬롯 config 정합성은 별도 관리.
4. 후보 두 Pod의 port-forward로 /notices MISS/HIT, 필터 BYPASS, /health UP, Secret 기반 인증 검증. 운영 게시글 변경 시험은 담당자 승인·정리 계획 하에 수행. 캐시가 FALLBACK만 반환하면 활성화 성공으로 판정하지 말 것. 승인된 ALB 전환 이후 표본 수집.
5. 장애 주입은 별도 시험 대상 Pod의 Redis endpoint 차단 또는 잘못된 host 설정으로 격리 시험. 전체 SG 변경/캐시 삭제는 다른 사용자 영향과 승인 확인 후 별도. HIT/MISS/FALLBACK·평균/P95·RDS 쿼리 수·본문 오류 확인. 기존 자동 배포 재개 전 두 슬롯 환경 일치와 운영 상태 확인.

아직 운영 Deployment/ALB 변경 없음. 실제 배포 명령 및 운영 시험은 PR 검사와 담당 승인 후 다음 단계.
