# 11/30 Redis 마스킹 증빙

실제 사용자 콘솔 결과를 필요한 부분만 잘라낸 PNG. 내부 IP/DNS, 계정/세션 식별자, 토큰 입력 및 관리 주소 제외. 원본 전체는 올리지 않는다.

- [1130-01-elasticache-masked.png](1130-01-elasticache-masked.png) — ElastiCache 7.1.0 단일 노드 Available, TLS 및 저장 암호화
- [1130-02-redis-commands-masked.png](1130-02-redis-commands-masked.png) — TLS/AUTH PONG, SET·GET·TTL52·DEL1·GET nil 및 임시 Pod 삭제
- [1130-03-secret-patch-masked.png](1130-03-secret-patch-masked.png) — Kubernetes Redis Secret patch 성공
- [1130-04-secret-pong-masked.png](1130-04-secret-pong-masked.png) — Secret 주입 Pod PONG 및 삭제
- [1130-05-baseline-masked.png](1130-05-baseline-masked.png) — Redis OFF 후보 8/8 HTTP200 및 Blue unchanged
- [1130-06-redis-hit-masked.png](1130-06-redis-hit-masked.png) — 실제 Green ON 8/8 HIT 및 Blue unchanged
- [1130-07-benchmark-masked.png](1130-07-benchmark-masked.png) — 100/100 HIT 평균15.61ms P95 51.46ms
- [1130-08-fallback-recovery-masked.png](1130-08-fallback-recovery-masked.png) — 격리 FALLBACK 4/4, 별도 정상 HIT 4/4, 임시 Pod 삭제 및 기존 배포 유지
- [1130-09-target-draining-masked.png](1130-09-target-draining-masked.png) — ALB 기존 Target draining 2개, 신규 healthy 2개

[상세 재현 및 한계](../../../verification/1130-redis-live-candidate.md)
