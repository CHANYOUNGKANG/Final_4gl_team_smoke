# Redis candidate-only verification (PR #42 dependency)
No production traffic switch. Do not use static notice jobs. Requires approved app PR #42 merged and CI/ECR artifact of that version, and agreed SG source; disable automatic deployment and confirm queue empty. Run on Ansible control host with existing EKS context, from reviewed repository checkout. The script acquires the existing shared lock, discovers current active slot and refuses unexpected routing, requires both slots Ready/Healthy and verifies ECR tag/digest. Never calls ModifyListener. It patches only inactive deployment after server dry-run and resourceVersion test. It checks active spec and HTTP before/after, then both candidate Pods via loopback port-forward.
 
Read artifact fields from Jenkins archived app/target/notice-ecr-image.txt (not arbitrary image). Set COMMIT, TAG, DIGEST in shell; enter primary hostname (no port, no token) with read -r REDIS_HOST; export REDIS_HOST. Do not paste real values into GitHub. Secret reference uses notice/smoke-redis-secret:REDIS_PASSWORD. No get secret needed.

```bash
python3 cicd/ansible/notice-redis-candidate.py enabled --commit "$COMMIT" --tag "$TAG" --digest "$DIGEST"
# only after plan passes and approval:
python3 cicd/ansible/notice-redis-candidate.py enabled --commit "$COMMIT" --tag "$TAG" --digest "$DIGEST" --apply
```

Modes: baseline (REDIS_ENABLED=false), enabled (TLS/AUTH live endpoint, HIT required on each Pod), fallback (isolated candidate only, reserved .invalid hostname, expects FALLBACK). Fallback is a synthetic connection failure, not a service-wide ElastiCache outage; immediately restore enabled mode after the test. A failed rollout may leave candidate changed; keep traffic on active slot and diagnose, do not switch. Neither mode nor script performs public writes, load tests, ALB changes, or production release. Four requests per Pod are smoke probes, not performance benchmark. After all tests and explicit release approval, verify both slots' cache invalidation compatibility before enabling traffic; old writer may leave cached data stale up to TTL. Avoid live Redis write test without agreed cleanup. HTTPS listener changes require separate handoff as in existing release tool.
