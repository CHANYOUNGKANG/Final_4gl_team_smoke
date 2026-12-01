# 11/30 DAY3 · S3 예약 동기화·CloudFront·RDS와 S3 복구 검증

담당: 이우빈 · AWS / 작업일: **2026-11-30, Asia/Seoul**

[기존 DAY3 화면 발췌](../verification/1130-observed-results.log) · [DAY2 이관 결과](1127-source-and-target-evidence.md)

기존 DAY3 자동 게시 문서의 유효한 관찰 기록을 보존하고, 후속 캡처·명령·시각과 확인 범위를 보완했다.

이 문서는 프로젝트에 공유된 **실제 터미널·콘솔 캡처를 회수해 확인한 기록**이다. 이번 GitHub 정리 과정에서 AWS 명령을 새로 실행한 것이 아니다. 아래 명령은 화면에 보이는 구간을 원래 순서로 발췌했으며, 실제 관리주소·버킷·리소스 ID·Pod 이름은 변수로 치환했다. 원문 전체 `.tf`·YAML·스크립트를 확보한 것으로 표시하거나 누락된 명령을 만들어 넣지 않는다. 공통 출처와 수집 범위는 [DAY3 증빙 목록](../verification/1130-day3-evidence.md)을 따른다.

## 1. 목적과 환경

| 검증 | 목적·선정 근거 | 이번에 확인한 범위 |
| --- | --- | --- |
| EFS → S3 예약 동기화 | 앱이 공유 볼륨에 새로 쓴 파일을 예약 작업이 S3로 옮기는지 확인한다. 객체 존재뿐 아니라 다운로드한 내용의 해시를 비교한다. | 예약 Job 성공, 두 시험 파일의 해시 일치, 두 번째 시험의 S3 발견까지 24초 |
| RDS PITR | 자동 백업의 복원 가능 시점으로 별도 DB를 복원해 데이터 조회와 복구 시간을 확인한다. | 시험 DB Available, TLS 접속·테이블/첨부 메타데이터 조회, 시험 DB 정리 |
| S3 버전 복원 | 실제 업무 객체와 분리한 시험 키로 삭제 마커 제거에 따른 복원을 확인한다. | 원본·복원 파일 SHA-256 및 `cmp` 일치, 시험 키의 버전 정리 |

- AWS 리전: `ap-northeast-2`. Kubernetes namespace: `notice`.
- 셸 실행 위치: Terraform 관리 EC2의 `ec2-user`. 동기화 확인은 홈 디렉터리, RDS·S3 복원 명령은 `smoke-monitoring` 프롬프트에서 관찰했다. Green Pod 안의 파일 명령은 `kubectl exec`로 실행했다.
- RDS 원본 조회 결과: MariaDB **10.11.19**, `db.t3.micro`, **20GiB gp3**, 저장 암호화 `true`, 공개 접근 `false`, **MultiAZ=false(Single-AZ)**. 복원 DB 접속 결과도 `10.11.19-MariaDB-log`다. 자동 백업 보존은 **1일**, 원본 DB 삭제 보호는 **true**이며 시험 DB의 삭제 보호 상태와 구분한다.
- 실제 CronJob 설명에서 AWS CLI 컨테이너 이미지 태그는 `public.ecr.aws/aws-cli/aws-cli:latest`였다. 고정된 AWS CLI 버전 번호나 이미지 digest는 이 자료에서 확인하지 못했다.
- DB 인증정보, 실제 엔드포인트, IAM 역할 ARN, S3 버킷·객체 식별자는 공개하지 않는다. 보안상 치환한 변수의 실제 값은 승인된 환경에서 별도로 제공받아야 한다.

## 2. S3 예약 동기화

### 확인된 구성

10:22 KST 업로드 캡처의 `kubectl describe cronjob` 및 조회 결과는 다음과 같다. YAML 원문이 아니라 **실제로 존재하는 CronJob의 조회 결과**다.

| 항목 | 확인값 |
| --- | --- |
| 일정 / 시간대 | `* * * * *` / `Asia/Seoul` |
| 동시 실행 정책 | `Forbid` |
| 시작 허용 지연 / Job 제한 | `startingDeadlineSeconds=60`, `activeDeadlineSeconds=300` |
| 성공·실패 Job 보관 개수 | 각각 2 |
| ServiceAccount | `smoke-s3-sync-sa` |
| 입력 | PVC `smoke-attachments-pvc`, `/var/smoke/attach` 읽기 전용 마운트 |
| 자원 요청 / 제한 | CPU 50m·메모리128Mi / CPU200m·메모리256Mi |
| 실행 내용 | STS 호출 주체 확인 후 역할 패턴 검사, `aws s3 sync` 실행 |
| 최초·최종 상태 | 시험 전 `suspend=true`, 시험을 위해 해제한 뒤 다시 `true` |

실제 설명 화면에 보인 동기화 명령 발췌:

```bash
aws s3 sync \
  /var/smoke/attach/ \
  "s3://$BUCKET/" \
  --region ap-northeast-2 \
  --no-follow-symlinks \
  --no-progress
```

버킷 값만 치환했다. 화면에 없는 추가 삭제 옵션이나 새 동기화 스크립트를 보완하지 않았다.

### 첫 번째 시험 — 32bytes 파일 및 예약 Job

1. Green Pod의 공유 경로에 만든 시험 파일을 두 Green Pod에서 조회했다. 두 출력 모두 **32bytes**, 같은 SHA-256이었다.
2. S3 `list-objects-v2`의 해당 키 조회는 처음 `null`이었다.
3. `suspend=false`로 변경하고 예약 실행을 관찰했다. 예약 Job 두 개가 각각 **Complete 1/1, 15초·13초**로 끝났다.
4. 다시 `suspend=true`로 바꾸고 Job 로그와 S3 객체를 확인했다. 로그에는 `S3 Sync Complete`가 나타났고, 객체는 AES256·32bytes였다.
5. S3 객체를 다운로드해 크기와 SHA-256을 대조했다.

화면에 확인된 핵심 명령 발췌:

```bash
kubectl describe cronjob smoke-s3-sync -n notice
kubectl get cronjob smoke-s3-sync -n notice \
  -o custom-columns='NAME:.metadata.name,SCHEDULE:.spec.schedule,SUSPEND:.spec.suspend,POLICY:.spec.concurrencyPolicy,DEADLINE:.spec.startingDeadlineSeconds'

kubectl exec -n notice "$GREEN_POD" -- \
  sh -c 'ls -l "$1" && sha256sum "$1" && cat "$1"' \
  sh "$TEST_PATH"

aws s3api list-objects-v2 \
  --bucket "$BUCKET" \
  --prefix "$S3_KEY" \
  --region "$REGION" \
  --query 'Contents[].{Key:Key,Size:Size,LastModified:LastModified}' \
  --output json

kubectl patch cronjob smoke-s3-sync -n notice \
  -p '{"spec":{"suspend":false}}'
kubectl get cronjob smoke-s3-sync -n notice
kubectl get jobs -n notice -w

kubectl patch cronjob smoke-s3-sync -n notice \
  -p '{"spec":{"suspend":true}}'
```

뒤이어 실제 화면의 `head-object` 및 다운로드 명령을 확인했다.

```bash
aws s3api head-object \
  --bucket "$BUCKET" \
  --key "$S3_KEY" \
  --region "$REGION" \
  --query '{Size:ContentLength,Encryption:ServerSideEncryption,LastModified:LastModified}' \
  --output table

S3_DOWNLOAD=$(mktemp /tmp/smoke-s3-check.XXXXXX)
aws s3 cp "s3://$BUCKET/$S3_KEY" "$S3_DOWNLOAD" \
  --region "$REGION" --no-progress &&
wc -c "$S3_DOWNLOAD" &&
sha256sum "$S3_DOWNLOAD"
```

확인값:

- 파일 크기 **32bytes**, S3 암호화 **AES256**.
- S3 `LastModified`: **2026-11-30T01:26:00Z**, 즉 10:26:00 KST.
- EFS 두 Pod와 S3 다운로드의 SHA-256: `22ed352e9bede6de3774ac428bbe6052d5427f38672f187bac0c26c3e64ef195`.

조회 목록에 함께 나타난 `smoke-s3-sync-manual`의 **24초**는 11/27 수동 Job의 기존 기록이다. 위 예약 Job 15초·13초와 구분한다.

### 두 번째 시험 — 새 파일의 S3 반영 관측 24초

일정을 다시 활성화한 뒤 다른 시험 파일을 만들었다. 화면의 시작 시각은 **2026-11-30 01:30:51 UTC(10:30:51 KST)**였다. `list-objects-v2`를 반복 조회해 같은 키가 발견됐을 때 종료 시각과 시작 시각의 차를 출력했다. 이는 한 차례의 **관측 지연**이며 보장된 최대 지연이나 전체 서비스 성능값이 아니다.

```bash
kubectl patch cronjob smoke-s3-sync -n notice \
  -p '{"spec":{"suspend":false}}'
kubectl get cronjob smoke-s3-sync -n notice

START_TIME=$(date +%s)
kubectl exec -n notice "$GREEN_POD" -- \
  sh -c 'set -C; date -u > "$1" && sha256sum "$1"' \
  sh "$TEST_PATH"
```

이후 실제 반복 조회 화면에서 확인한 결과는 다음과 같다. 반복문의 전체 원문 파일은 확보하지 않았으며, 화면에 보인 결과를 발췌한다.

```text
01:30:59 - 동기화 확인 중
01:31:04 - 동기화 확인 중
01:31:10 - 동기화 확인 중
S3 동기화 확인 성공
측정 소요 시간: 24초
```

```bash
aws s3 cp "s3://$BUCKET/$S3_KEY" - \
  --region "$REGION" --no-progress | sha256sum
kubectl patch cronjob smoke-s3-sync -n notice \
  -p '{"spec":{"suspend":true}}'
kubectl get cronjob smoke-s3-sync -n notice
kubectl get jobs -n notice
```

EFS 생성 출력과 S3 다운로드의 SHA-256은 모두 `f4effa4fb884b539f8d07c3713f2c1383ee5a121d9c78474949224e659d7b49d`였다. 마지막 두 예약 Job은 각각 **Complete 1/1·14초·14초**이며, 최종 CronJob은 **SUSPEND=True, ACTIVE=0**이다.

![S3 예약 동기화 24초 및 최종 정지 상태](../evidence/1130-s3-scheduled-sync-masked.png)

**캡처 1 — 예약 동기화:** 두 번째 시험의 S3 발견 소요시간·다운로드 해시·예약 Job 성공·최종 정지 상태를 증명한다. 상시 운영 재개나 장기간 안정성을 증명하지 않는다. 이 CronJob의 정지는 ChatGPT의 17:20 GitHub 게시 일정과 별개다.

## 3. CloudFront·OAC와 첨부 전달 경로

기존 DAY3 기록의 11:01 KST 업로드 화면에서는 배포 `Enabled=true`, 조회 상태 `InProgress`였다. 이후 **11:04:31 KST 업로드된 `image(20261130-020432).png`에서는 `Deployed`, enabled true, `redirect-to-https`, 허용 메서드 HEAD·GET**을 확인했다. 앞선 배포 중 상태를 경과로 보존하고 최신 확인 상태를 갱신한다.

OAC 조회는 `sigv4`·`always`·origin type `s3`였고, 버킷 정책은 CloudFront 서비스 주체의 `s3:GetObject`를 해당 배포의 `AWS:SourceArn`으로 제한했다. 실제 동일 첨부의 S3 직접 HTTPS는 **403**, CloudFront HTTPS는 **200**, 다운로드 **189525bytes·기존 첨부 SHA-256 일치**였다. 동일 URL 3회 요청은 HTTP/2 200, **Miss→Hit→Hit**, 후속 age 2·4였다. 이 자료는 공개 S3 원본 접근 차단과 CloudFront 전달·캐시를 확인한 것이며 ALB 서비스 HTTPS 완료나 성능 개선율로 해석하지 않는다.

실제 조회·검증 명령, OAC·Public Access Block과 해시, 대표 캡처는 [CloudFront·실제 앱·접근 권한 상세 기록](../infrastructure/1130-cloudfront-and-access.md#3-cloudfrontoac비공개-s3)에 통합했다. 배포 ID·도메인·버킷·객체 키는 공개하지 않는다. `FILE_BASE_URL` 값의 비공개 인계와 업무 앱 적용·복귀는 구분하며, S3 예약 동기화의 상시 재개와 함께 담당자 간 적용 조건을 확인해야 한다.

## 4. RDS PITR 복원과 데이터 조회

### 순서와 관측 시간

`image(20261130-032323).png`의 실제 조회에서 원본 DB의 `BackupRetentionPeriod=1`, 백업 창 **15:14–15:44 UTC(다음 날 00:14–00:44 KST)**, `DeletionProtection=true`, `MultiAZ=false`를 확인했다. 자동 스냅샷 목록에는 **UTC 생성일 11/27·11/28·11/29의 3개가 available**로 표시됐다. 이는 관찰된 스냅샷 목록이며 보존 기간을 3일로 설정했다는 뜻은 아니다.

이어 `033217`의 자동 백업 조회는 상태 `active`, 복원 가능 구간 **2026-11-29T03:25:00Z~2026-11-30T03:25:00Z**였다. 콘솔 **특정 시점으로 복원** 화면에서 시험용 DB를 준비했다. 입력 화면의 지정 시각은 **2026-11-30 12:24 KST**였다. 입력 양식 자체는 성공 증빙으로 사용하지 않고 이후 실제 `creating`·`available` 조회와 접속 결과를 연결한다.

```bash
mkdir -p ~/smoke-restore-test
date -u +%FT%TZ | tee ~/smoke-restore-test/start-time.txt
```

출력 **2026-11-30T03:42:28Z** 이후 `describe-db-instances`에서 시험 DB `creating`, 저장 암호화 `true`, 공개 접근 `false`를 확인했다. 이 시각은 로컬 타이머 시작이며 복원 API 제출 시각을 직접 측정한 것과는 다르다.

```bash
if aws rds wait db-instance-available \
  --region ap-northeast-2 \
  --db-instance-identifier "$RESTORE_DB_ID" \
  --no-cli-pager
then
  date -u +%FT%TZ | tee ~/smoke-restore-test/available-time.txt

  START=$(date -d "$(cat ~/smoke-restore-test/start-time.txt)" +%s)
  END=$(date -d "$(cat ~/smoke-restore-test/available-time.txt)" +%s)
  ELAPSED=$((END - START))

  echo "DB 복원 소요 시간: $((ELAPSED / 60))분 $((ELAPSED % 60))초" \
    | tee ~/smoke-restore-test/restore-duration.txt
else
  echo "복원 완료 확인 실패 - RDS 상태 재조회 필요"
fi
```

```text
2026-11-30T03:55:03Z
DB 복원 소요 시간: 12분 35초
```

![RDS Available까지 관측 소요시간](../evidence/1130-rds-restore-duration-masked.png)

**캡처 2 — RDS 복원 시간:** 12:42:28 → 12:55:03 KST의 **Available까지 관측 소요 12분35초**다. 데이터 조회와 앱 연결 검증은 그 뒤에 수행했으므로 애플리케이션 전체 RTO라고 표시하지 않는다. 이 작업은 PITR이며 스냅샷 복원과 구분한다.

### 인증 오류와 후속 TLS 접속

앱 DB 사용자 `boarduser`로 접속했을 때 **ERROR 1045(28000), Access denied**가 나타났다. 이 오류만으로 비밀번호 오류를 확정하지 않는다. 이후 복원 DB의 `Endpoint.Address`와 `MasterUsername`을 조회해 관리 사용자로 접속했고 실제 MariaDB 프롬프트를 확인했다.

```bash
mariadb -h "$RESTORE_HOST" \
  -P 3306 \
  -u "$MASTER_USER" \
  --ssl-ca="$HOME/smoke-restore-test/global-bundle.pem" \
  --ssl-verify-server-cert \
  -p boarddb
```

```sql
SELECT USER(), CURRENT_USER();
SHOW SESSION STATUS LIKE 'Ssl_cipher';
SELECT User, Host FROM mysql.user WHERE User = 'boarduser';
SHOW FULL TABLES;
SELECT * FROM v_migration_check;
SELECT id, board_id, file_size, sha256
  FROM board_file
  WHERE id = 8 AND board_id = 17;
```

- 서버 버전 **10.11.19-MariaDB-log**.
- TLS cipher **TLS_AES_256_GCM_SHA384**.
- `board`, `board_file`, `inquiry` 테이블과 `v_migration_check` 뷰 확인.
- 앱 DB 사용자의 허용 Host 패턴은 앱 서브넷 두 곳으로 표시됐다. 공개 기록에는 실제 Host 패턴을 옮기지 않는다. 관리 사용자로 조회가 성공한 것을 앱 사용자 권한 변경 완료로 기록하지 않는다.

### 복원 시점의 데이터

후속 `SELECT UTC_TIMESTAMP()` 출력은 **2026-11-30 04:48:53 UTC(13:48:53 KST)**였다.

| 항목 | 복원 DB 실제 조회 결과 |
| --- | --- |
| notice_count / file_count / inquiry_count | **15 / 2 / 6** |
| content_digest | `6b3722853dd29424b99522d46f4cbde715badac8390845577ab43065c5e42670` |
| file_digest | `92729e79b687e9093eb2b6b38d6e78e2574f6bf069c8a7e783ef73b747a2d168` |
| 첨부 ID8 / board_id17 | **189525bytes**, SHA-256 `069a3999ebd30bab566730c80d0e4a8f227250d13634235dcfa0ce3e876a3120` |
| 첨부 ID9 / board_id19 | **159bytes**, SHA-256 `f1c0889d7520c87c583c5311b0dc6b595ba9b4b8d298d47b40b2e9212e9ed769` |

첨부 ID8의 메타데이터는 [DAY2에 확인한 원본 첨부](1127-source-and-target-evidence.md)와 일치한다. **DAY2의 14/1/6과 이번 복원 DB의 15/2/6은 서로 다른 시점의 값**이다. 회수한 두 데이터 화면은 모두 복원 DB 조회이므로 이를 근거로 당일 운영 원본 DB와 전체 건수·digest가 동일하다고 단정하지 않는다. 그 동시 대조 출력은 이번 수집에서 확보하지 못했다.

### 시험 자원 정리

실제 기록에는 시험 DB 삭제 요청 후 `deleting` 상태가 나타났고, 다음 전체 DB 목록에는 원본 DB만 `available`로 남았다. 시험 DB용 보안 그룹을 지정한 ENI 조회는 `[]`였다. **시험 DB 정리는 확인했으나 보안 그룹 자체 삭제 결과는 이 화면만으로 확인하지 못했다.** 원본 DB 삭제·변경을 수행했다는 기록이 아니다.

## 5. S3 삭제 마커 제거를 통한 복원

버전 관리가 Enabled인 버킷에서 실제 업무 파일과 구분한 `restore-tests/day3-<UUID>.txt` 시험 키를 사용했다. 원래 버전과 삭제 마커를 따로 조회한 뒤, 시험 키·버전 조건을 확인하고 **삭제 마커만 지정하여 제거**했다. 명령 화면에서 실제 값으로 표시된 버킷·객체·버전 ID는 아래 변수로 치환한다.

확인된 실행 순서:

1. `get-bucket-versioning` → Enabled.
2. 로컬 **23bytes** 시험 파일 생성·SHA-256 조회 후 `put-object --server-side-encryption AES256`으로 업로드, 원래 VersionId 보관.
3. VersionId를 지정하지 않은 `delete-object`로 삭제 마커 생성.
4. `list-object-versions`로 원래 버전과 삭제 마커 확인. `head-object`는 **404 Not Found**였다.
5. 시험 키 패턴 및 원래 버전과 마커가 서로 다름을 검사한 다음 삭제 마커를 제거.
6. 복원 객체 다운로드, SHA-256 및 `cmp -s` 대조.

실제 명령의 핵심 발췌:

```bash
aws s3api head-object \
  --bucket "$BUCKET" \
  --key "$TEST_KEY" \
  --region "$REGION"
```

```text
An error occurred (404) when calling the HeadObject operation: Not Found
```

그다음 화면에서 시험 키와 삭제 마커를 확인한 뒤 실행했다.

```bash
aws s3api delete-object \
  --bucket "$BUCKET" \
  --key "$TEST_KEY" \
  --version-id "$DELETE_MARKER" \
  --region "$REGION"

sha256sum "$LOCAL_FILE" "$RESTORED_FILE" &&
cmp -s "$LOCAL_FILE" "$RESTORED_FILE" &&
echo "S3 RECOVERY PASS"
```

```text
원본 파일 SHA-256: eb9df782f29dfb3d3835cccb88d6e98df1a4438fd01d8a2a0acd175db68d23bf
복원 파일 SHA-256: eb9df782f29dfb3d3835cccb88d6e98df1a4438fd01d8a2a0acd175db68d23bf
S3 RECOVERY PASS
```

위 두 해시 줄의 파일명 표기는 설명용으로 정리했다. 해시와 PASS는 실제 화면에서 확인했다. 원래 시험 객체는 **23bytes**, `LastModified=2026-11-30T04:55:19Z`였다. 앞선 예약 동기화의 32bytes 파일과 다른 시험이다.

![S3 버전 복원 후 내용 일치](../evidence/1130-s3-version-recovery-masked.png)

**캡처 3 — S3 버전 복원:** 다운로드한 객체의 해시와 로컬 원본 해시, `cmp` 후 PASS를 증명한다. 전체 버킷 복구나 업무 서비스 복구 시간의 검증으로 확대하지 않는다.

시험 후 원래 시험 VersionId를 지정해 삭제했다. 이어 같은 prefix의 `list-object-versions` 결과에는 `Versions`·`DeleteMarkers`가 없고 `RequestCharged`·`Prefix`만 남았다. 해당 시험 키의 정리는 확인했다. S3 복원 소요시간을 별도로 측정한 출력은 없다.

## 6. 인계·미확인·다음 작업

- **CI/CD와 운영 인계:** 예약 동기화는 검증 후 `suspend=true`다. 상시 운영 재개 시점·일정을 합의하고, 실제 신규 업무 첨부의 자동 반영을 확인해야 한다. 시험 파일의 성공을 상시 운영 재개로 표시하지 않는다.
- **데이터 검증 보완:** 복원 DB 15/2/6의 기준 시점과 당일 운영 원본 데이터를 함께 대조할 출력이 필요하다. 이미 확보한 DAY2 원본·해시를 다시 제출하도록 요구하지 않는다.
- **복원 후 앱 연결:** 관리 사용자 TLS 조회와 실제 앱의 복원 DB 접속 전환·기능 검증은 구분한다. 후자는 이 자료에서 미확인이다.
- **정리 확인:** 시험 RDS·S3 시험 키 정리는 확인했다. 시험 SG 자체 삭제 및 첫·두 번째 예약 동기화 시험 파일의 정리 여부는 별도 근거가 필요하다.
- **소스 한계:** EC2에 저장된 타이머 파일, 전체 터미널 원문, CronJob YAML·Terraform 원문을 직접 파일로 수집하지 않았다. 실행 화면에서 확인한 명령·설정·결과만 기록했다.

## 7. 원본 첨부와 시각

아래는 실제 원본 PNG의 **업로드 시각(KST)**이다. 파일명에 포함된 숫자는 식별용으로 유지했고, 업로드 시각을 실행 시각으로 바꾸어 쓰지 않았다. 원본 파일명·업로드 시각과 공개 캡처의 대응은 [공통 증빙 목록](../verification/1130-day3-evidence.md)을 참조한다.

| 원본 파일명 | 업로드 시각 | 확인 내용 |
| --- | --- | --- |
| `image(20261130-012230).png` | 10:22:29 | CronJob 설정·명령·자원 요청 |
| `image(20261130-012252).png` | 10:22:51 | Forbid·두 Green Pod의 첫 파일32bytes/해시 |
| `image(20261130-012811).png` | 10:28:10 | 예약 해제·두 Job15초/13초·다시 정지 |
| `image(20261130-012827).png` | 10:28:26 | S3 AES256·32bytes·다운로드 해시 |
| `image(20261130-013213).png` | 10:32:12 | 두 번째 파일 생성 시각·EFS 해시·반복 조회 |
| `image(20261130-013230).png` | 10:32:29 | S3 발견24초·해시·두 Job14초·정지 |
| `image(20261130-020122).png` | 11:01:21 | CloudFront 초기 InProgress·OAC 조회 |
| `image(20261130-020139).png` | 11:01:38 | S3 정책·직접403/CloudFront200·해시 |
| `image(20261130-020155).png` | 11:01:54 | 동일 객체 Miss→Hit→Hit |
| `image(20261130-020432).png` | 11:04:31 | CloudFront Deployed·HTTPS 리다이렉트·PAB |
| `image(20261130-032323).png` | 12:23:22 | 원본 DB 백업 보존1일·삭제 보호·자동 스냅샷3개 |
| `image(20261130-033217).png` | 12:32:15 | 원본 DB 구성·자동 백업 창 |
| `image(20261130-033850).png` | 12:38:49 | PITR 입력 화면 — 성공 근거와 구분 |
| `image(20261130-034355).png` | 12:43:54 | 화면 내부 타이머12:42:28·creating |
| `image(20261130-043926).png` | 13:39:25 | 화면 내부 Available 관측12:55:03·12분35초 |
| `image(20261130-044351).png` | 13:43:50 | 앱 DB 사용자 인증 오류1045 |
| `image(20261130-044631).png` | 13:46:30 | 관리 사용자 TLS 접속·버전 |
| `image(20261130-044645).png` | 13:46:44 | TLS cipher·복원 DB 건수/첨부 메타데이터 |
| `image(20261130-045217).png` | 13:52:16 | 화면 내부 DB 시각13:48:53·15/2/6·available |
| `image(20261130-045258).png` | 13:52:57 | 시험 DB deleting·원본 available |
| `image(20261130-045702).png` | 13:57:01 | S3 버전관리·시험 객체·삭제 마커 |
| `image(20261130-045717).png` | 13:57:16 | 삭제 마커 제거·복원 다운로드 |
| `image(20261130-045728).png` | 13:57:27 | S3 원본/복원 SHA·cmp PASS |
| `image(20261130-050207).png` | 14:02:06 | S3 시험 버전 정리 후 조회 |
| `image(20261130-050228).png` | 14:02:27 | 시험 RDS 삭제 후 원본만 available·시험 SG ENI없음 |
