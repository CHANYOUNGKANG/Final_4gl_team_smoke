# 2026-12-02 DAY5 — EFS·S3·CloudFront 경로 검증과 복구 상태

담당: **이우빈 · AWS**. 기존 스토리지 경로에서 두 배포 슬롯의 파일 공유, 단발 동기화, 비공개 S3·CloudFront 읽기, 테스트 객체 삭제를 확인했다. 기존 설계·IAM·배포 구성을 임의로 바꾸지 않았으며, 이 문서는 프로젝트의 실제 당일 화면을 정리한 것이다.

## 1. 실제 수행 순서와 결과

| 순서 | 원본 업로드 KST | 실행·결과 | 증빙 |
| --- | --- | --- | --- |
| 1 | 14:45:15 | Blue 컨테이너에서 EFS 마운트의 테스트 파일 작성, Blue·Green에서 같은 내용과 SHA256 확인 | [EFS 두 슬롯](../evidence/1202-efs-blue-green-sha256-masked.png) |
| 2 | 14:47:00 | 단발 Job을 server dry-run 후 생성, Complete1/1·23초, 지정 파일의 S3 upload 로그 | [단발 Job](../evidence/1202-s3-oneoff-job-cron-suspended-masked.png) |
| 3 | 14:49:59 | 같은 객체에 S3 직접 HTTP403, CloudFront HTTP200, 파일 내용·SHA256 일치 | [접근·무결성](../evidence/1202-s3-private-cloudfront-sha256-masked.png) |
| 4 | 14:54:40 | S3 테스트 객체 삭제, 명시 리전·`--no-paginate` 재조회 `KeyCount=0` | [정리 결과](../evidence/1202-storage-test-object-cleanup-masked.png) |

업로드 시각을 정확한 명령 실행 시각으로 바꾸지 않는다. 테스트 키의 UTC 시각은14:44:42 KST에 해당하지만 모든 후속 명령이 같은 시각에 실행됐다는 뜻은 아니다.

## 2. EFS 파일 작성·교차 읽기

실행 화면은 EC2의 `ec2-user` 터미널이며 `kubectl exec`로 `notice` 네임스페이스의 Blue·Green 애플리케이션 컨테이너에 들어간다. 관리 호스트·Pod 식별자는 공개 사본에서 제거했다. 연결 세션의 AWS ARN·Kubernetes 권한 전체는 이 화면만으로 확인하지 않는다.

다음은 실제 화면에서 확인된 명령이다. 파일 경로·변수·순서를 유지하고 프롬프트만 생략했다.

```bash
TEST_ID=$(date -u +%Y%m%d%H%M%S)
TEST_KEY="smoke-verification/efs-s3-${TEST_ID}.txt"
JOB_NAME="smoke-s3-test-${TEST_ID}"

echo "TEST_KEY=$TEST_KEY"
echo "JOB_NAME=$JOB_NAME"

kubectl exec -n notice deployment/notice-blue \
  -c notice -- sh -ec '
  mkdir -p /var/smoke/attach/smoke-verification
  printf "SMOKE EFS S3 CloudFront verification\n" \
    > "/var/smoke/attach/$1"
  cat "/var/smoke/attach/$1"
  sha256sum "/var/smoke/attach/$1"
' sh "$TEST_KEY"

kubectl exec -n notice deployment/notice-green \
  -c notice -- sh -ec '
  cat "/var/smoke/attach/$1"
  sha256sum "/var/smoke/attach/$1"
' sh "$TEST_KEY"
```

두 슬롯에서 `SMOKE EFS S3 CloudFront verification`과 동일한 SHA256을 반환했다.

```text
e17b925f55dbbd365bceb4d9e080cfacdb88cc65e34e7bc863531c9e0466fa46
```

이 SHA256은 알려진 테스트 문자열 파일의 체크섬이며 리소스 ID나 인증값이 아니다. 결과는 해당 파일의 공유·동일성 검증이며 모든 파일의 백업·복구 완료를 뜻하지 않는다.

## 3. 단발 S3 Job과 정기 실행 상태

화면에 있는 실제 명령 순서:

```bash
kubectl create -f s3-test-job.json \
  --dry-run=server
kubectl create -f s3-test-job.json
kubectl wait \
  --for=condition=complete \
  "job/$JOB_NAME" \
  -n notice \
  --timeout=180s
kubectl logs "job/$JOB_NAME" -n notice
kubectl get job "$JOB_NAME" -n notice
kubectl get cronjob smoke-s3-sync -n notice
```

server dry-run 생성 가능 → 실제 created → condition met → 지정 파일 upload → `Complete`, `1/1`, `23s` 순서가 보인다. 실행 로그의 STS assumed-role은 S3 동기화 역할이며 계정·세션 ID는 치환했다. `s3-test-job.json` 전체 원문은 확보하지 못했으므로 실행한 JSON처럼 재구성하지 않는다.

같은 화면에서 기존 `smoke-s3-sync` CronJob은 `* * * * *`, `Asia/Seoul`, **Suspend=True**, Active0이다. 따라서 단발 Job 성공을 정기 CronJob 재개·정기 동기화 성공으로 표현하지 않는다. 정기 실행 재개 여부는 배포·Descheduler와의 협업 상태를 확인해 결정해야 한다.

## 4. S3 차단·CloudFront 응답·동일성

CloudShell형 `~ $` 프롬프트에서 다음 명령과 결과가 확인됐다. 원문에 사용된 `BUCKET`, `REGION`, `CF_DOMAIN` 변수의 실제 주소는 공개하지 않는다.

```bash
curl -sS \
  --connect-timeout 5 \
  --max-time 30 \
  -o /dev/null \
  -w 'S3 HTTP_CODE=%{http_code}\n' \
  "https://${BUCKET}.s3.${REGION}.amazonaws.com/${TEST_KEY}"

curl -fsS \
  --connect-timeout 5 \
  --max-time 30 \
  -o /tmp/smoke-cdn-verification.txt \
  -w 'CloudFront HTTP_CODE=%{http_code}\n' \
  "https://${CF_DOMAIN}/${TEST_KEY}" \
  && cat /tmp/smoke-cdn-verification.txt \
  && sha256sum /tmp/smoke-cdn-verification.txt
```

실제 결과는 S3 **403**, CloudFront **200**, 동일 테스트 문자열과 앞의 SHA256이다. 이는 단일 테스트 객체의 비공개 직접 접근 차단·배포 경로·내용 동일성을 검증한다. S3 정책/OAC 전체 구성이나 모든 객체의 접근 제어를 이 한 화면만으로 확정하지 않는다.

## 5. 테스트 객체 정리

삭제 화면에 `aws s3 rm`의 해당 테스트 객체 삭제 결과가 있다. 첫 `list-objects-v2 --query KeyCount --output text`는 **None**을 반환했고, 리전 `ap-northeast-2`와 `--no-paginate`를 명시한 후속 조회는 **0**이었다. 두 경과를 함께 보존한다. 최초 None의 원인은 자료만으로 확정하지 않는다.

`head-object` 명령은 보이지만 그 결과 표가 보이지 않으므로 객체 크기·암호화값을 그 명령의 검증 결과로 만들어 넣지 않는다. S3의 해당 테스트 키 삭제까지 확인했으며 CloudFront 캐시 무효화, EFS 파일 삭제, Kubernetes Job 삭제 또는 모든 테스트 데이터 정리 완료는 이 화면으로 확인하지 못했다.

## 6. 백업과 실제 HA 상태

| 항목 | 당일 실제 확인 | 한계·다음 확인 |
| --- | --- | --- |
| [RDS 백업 화면](../evidence/1202-rds-backups-snapshots-masked.png), 14:11:30 업로드 | MariaDB·db.t3.micro 사용 가능, 자동 백업 활성1Day, 최근 복원 가능 시각14:05 KST, 자동 스냅샷3개 사용 가능 | 이 화면은 복원 리허설 성공·실제 RTO/RPO 측정·Multi-AZ를 증명하지 않음 |
| [Redis 구성 화면](../evidence/1202-redis-single-node-ha-disabled-masked.png), 14:12:43 업로드 | Redis7.1.0·cache.t3.micro·Available, 샤드1·노드1, 전송/저장 암호화 활성 | **다중 AZ·자동 장애 조치 비활성화**. Redis HA 완료로 기록하지 않음 |

공용 고가용성 설계와 실제 단일 노드 Redis의 차이는 팀 협의 항목이다. 비용·복구 목표를 확인하기 전 임의 증설·failover 활성화·복원 시험을 실행하지 않는다. 현재 자료는 백업 자산 존재와 설정 상태를 보여주며 복원 성공은 별도의 실행 근거가 필요하다.

## 7. 인계·미확보 자료

- 단발 Job JSON 원문과 실제 배포 구성의 대응 관계를 확보하면 재현 문서에 추가한다. 기존 EFS·S3·CloudFront 설정을 임의로 복원하지 않는다.
- 정기 S3 CronJob은 현재 중지 상태로 기록한다. 반복 동기화 운영 여부를 CI/CD 담당과 확인한다.
- Redis 단일 노드와 백업 보존1Day의 운영·비용 선택을 공통 요구사항과 대조한다. 이번 문서화에서 값을 변경하지 않는다.
- 실제 복원 리허설·테스트 파일의 EFS/캐시 정리 결과는 미확보다. 이미 확보한 S3 삭제·0조회·동일 SHA256 캡처는 다시 요청하지 않는다.
