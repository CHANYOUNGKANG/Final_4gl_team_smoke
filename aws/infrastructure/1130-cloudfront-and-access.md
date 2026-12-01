# 2026-11-30 DAY3 — CloudFront·실제 앱 경로·접근 권한 확인

## 기록의 범위와 근거

이 문서는 이우빈이 11/30 프로젝트 대화에 올린 **실제 터미널·AWS 콘솔 캡처**를 읽어 작성했다. 이번 GitHub 정리 과정에서 AWS 명령을 다시 실행하거나 인프라를 변경하지 않았다. 아래 명령은 화면에서 확인한 실행 내용의 공개용 발췌이며, 전체 Terraform·IAM·Kubernetes 설정 파일을 복원한 것이 아니다. 관리 주소·AWS 식별자·엔드포인트는 변수로 치환했다.

원본 파일명, 업로드 시각, 근거 종류와 검색 범위는 [DAY3 증빙 기록](../verification/1130-day3-evidence.md)을 따른다. 파일명의 시각은 원본을 구별하기 위한 값이며, 첨부 업로드 시각을 명령 실행 시각으로 간주하지 않는다. 팀원이 수행한 CI/CD·앱 검증은 기존 팀 문서로 연결한다.

[공통 아키텍처](../../docs/architecture/README.md) · [IP·통신 허용표](../../docs/architecture/ip-plan.md) · [AWS 작업일지](../WORKLOG.md) · [인계 Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)

## 1. 목적·환경·기술의 역할

- **실제 업무 앱 확인:** Green의 건강 상태·공지·첨부를 통해 RDS·EFS 연동을 확인한다. 정적 테스트 페이지의 응답과 실제 JSP 업무 앱의 응답을 구분한다.
- **첨부 전달 경로 분리:** CloudFront가 OAC로 비공개 S3 객체를 읽게 하고, S3 직접 접근 차단·CloudFront 다운로드·원본 해시를 함께 확인한다. S3 예약 동기화와 업무 앱의 `FILE_BASE_URL` 전환은 별도 운영 조건이다.
- **캐시 기반 마련:** Redis의 실제 구성과 암호화 상태를 확인하고, TLS/AUTH 및 앱 캐시 검증은 수행한 팀원의 근거를 연결한다.
- **접근 범위 정리:** Redis 시험용 임시 RBAC 회수, 앱 Secret의 키 존재, Pod ENI의 SG, 관리 SG의 저장된 인바운드를 확인한다. 특정 권한 회수와 전체 IAM 최소 권한 완료를 구분한다.

| 범위 | 실제 확인한 환경·값 | 확인 한계 |
| --- | --- | --- |
| AWS 조회 | 서울 `ap-northeast-2`, Terraform 작업 호스트의 `ec2-user`; 일부 명령 위치 `~/smoke-monitoring` | 해당 호스트의 OS·AWS CLI·kubectl 버전 출력은 이번 캡처에서 미확보 |
| EKS 앱 | `notice` namespace, Blue/Green Deployment·Service·TargetGroupBinding | 후속 배포가 있으므로 오전 이미지와 최종 운영 커밋을 혼동하지 않음 |
| 오전 Green | JSP 앱 표시 버전 `1.1.0`, 커밋 `66d6544`, `/health`의 status/db/storage 모두 UP | 표시 버전만으로 후속 배포의 커밋·digest가 같다고 보지 않음 |
| Redis 콘솔 | Redis OSS `7.1.0`, `cache.t3.micro`, shard 1·node 1 | Redis CLI·클라이언트 라이브러리 버전은 해당 콘솔로 확인할 수 없음 |
| 권한 회수 검증 | Terraform 측 `ec2-user`와 Ansible 측 `ansadmin`의 실행 주체를 분리 | 두 주체의 `can-i` 결과를 같은 권한 시험으로 합치지 않음 |

![공통 설계 — 실제 완료 범위는 본문의 증빙으로 구분](../../docs/images/architecture.svg)

## 2. 오전 Green의 실제 업무 경로와 ALB 확인

### 2.1 건강 상태와 공지 목록

원본 `image(20261130-004350).png`에서 Terraform 작업 호스트의 loopback 포트 전달 경로로 조회했다. 아래 주소는 관리 서버 주소가 아닌 로컬 loopback이다.

```bash
curl -sS --max-time 10 \
  -w '\nHTTP %{http_code}\n' \
  http://127.0.0.1:18081/health

curl -sS --max-time 10 \
  -w '\nHTTP %{http_code}\n' \
  http://127.0.0.1:18081/version

curl -sS --max-time 10 \
  -o /dev/null \
  -w '공지 목록 HTTP %{http_code}\n' \
  http://127.0.0.1:18081/notices
```

실제 `/health` 응답은 `status=UP`, `db=UP`, `storage=UP`, `app=haedeun-notice`, `version=1.1.0`, `color=green`, `commit=66d6544` 및 HTTP 200이었다. `/version`과 `/notices`도 HTTP 200이었다. `image(20261130-011536).png`의 공지 1·2페이지 HTML에는 **총 14건**과 게시글 ID 17의 첨부 링크가 보인다. 이는 해당 조회 시점의 앱 결과이며, 이후 PITR 복원 DB에서 확인한 15/2/6 건수와 다른 시점이다.

### 2.2 첨부 조회 오류와 후속 성공

같은 `011536` 화면에는 게시글·첨부 ID 입력 후 HTTP 404가 발생한 경과가 있다. 이 실패를 삭제하지 않고, `011710`의 후속 성공과 구분한다. 후속 화면에서는 게시글 ID 17의 HTML에서 실제 다운로드 링크를 찾아 `FILE_ID=8`을 확인했다.

```bash
BOARD_ID=17
curl -fsS "http://127.0.0.1:18081/view.jsp?id=$BOARD_ID" \
  | grep -oE '/download\.jsp\?id=[0-9]+' \
  | sort -u

FILE_ID=$(curl -fsS "http://127.0.0.1:18081/view.jsp?id=$BOARD_ID" \
  | grep -oE '/download\.jsp\?id=[0-9]+' \
  | sort -u \
  | cut -d= -f2)
echo "FILE_ID=$FILE_ID"
```

후속 다운로드·`wc -c`·`sha256sum` 결과는 **HTTP 200, 189,525bytes**, SHA-256 `069a3999ebd30bab566730c80d0e4a8f227250d13634235dcfa0ce3e876a3120`이었다. [DAY2 실제 첨부 대조](../migration/1127-source-and-target-evidence.md)의 해시와 같다. 오늘 새 파일을 이관한 것으로 다시 세지 않고, 기존 첨부가 실제 JSP 경로에서도 동일하게 내려받아졌다는 후속 검증으로 기록한다.

새 게시글·159bytes 첨부의 교차 Pod 업로드/다운로드와 최초 전환은 **CI/CD 담당자의 작업**이다. [실제 JSP 통합 실측](../../cicd/verification/1130-jsp-attachment-and-first-switch.md)에 게시글 ID 19·첨부 ID 9·SHA 대조와 당시 전환 직후 404 1회가 기록되어 있다. 이를 우빈 개인의 앱 구현 실적으로 바꾸지 않는다.

### 2.3 ALB 상태의 시간별 변화

| 원본 | 확인한 결과 | 해석 |
| --- | --- | --- |
| `image(20261130-004912).png` | 오전 Blue·Green 각 대상 2개 healthy | 당시 대상 상태 |
| `image(20261130-013727).png` | Blue 건강 경로 `/`, Green `/health`; Green 대상 2개 healthy | 초기 두 슬롯의 경로가 서로 달랐음 |
| `image(20261130-032635).png` | Blue·Green 모두 `/health`; Blue 대상 2개가 8080에서 healthy | 후속 Blue 경로 변경 확인. 이 화면의 health 표는 Blue 대상 조회임 |

후속 화면에서 실행한 조회 명령의 일부다.

```bash
aws elbv2 describe-target-groups \
  --region ap-northeast-2 \
  --names smoke-blue-tg smoke-green-tg \
  --query 'TargetGroups[].{Name:TargetGroupName,Path:HealthCheckPath}' \
  --output table
```

이후 양쪽 실제 JSP의 자동 전환·합성 실패·복귀와 연속 요청 검증은 [CI/CD 실제 롤백 기록](../../cicd/verification/1130-jsp-live-rollback.md)을 참조한다. 이는 팀원의 Jenkins 실행 근거이며, 워커 중단 시험이나 ALB HTTPS 완료로 확대하지 않는다. 최종 활성 슬롯·커밋은 최신 CI/CD 기록을 따른다.

## 3. CloudFront·OAC·비공개 S3

### 3.1 구성 조회와 배포 완료

`image(20261130-020122).png`의 최초 조회는 CloudFront `InProgress`, enabled true였다. 같은 화면의 실제 OAC 조회에서는 `SigningProtocol=sigv4`, `SigningBehavior=always`, `OriginAccessControlOriginType=s3`가 확인됐다. 이후 `020432` 조회에서는 **Deployed, enabled true, redirect-to-https, 허용 메서드 HEAD·GET**이 확인됐다.

`020139`의 실제 버킷 정책에는 CloudFront 서비스 주체의 `s3:GetObject`와 해당 배포의 `AWS:SourceArn` 조건이 보인다. 공개본에서는 실제 버킷·배포 식별자를 가렸다. 화면에 보이는 정책·조회 결과는 확인했으나, 전체 배포 설정 JSON이나 사용한 IaC 파일 원문은 확보하지 못했다. 실행한 설정 파일처럼 새로 재구성하지 않는다.

```bash
aws s3api get-bucket-policy \
  --bucket "$BUCKET" \
  --region ap-northeast-2 \
  --query Policy \
  --output text | python3 -m json.tool

aws cloudfront get-distribution \
  --id "$CF_ID" \
  --query 'Distribution.{Status:Status,Enabled:DistributionConfig.Enabled,ViewerProtocol:DistributionConfig.DefaultCacheBehavior.ViewerProtocolPolicy,Methods:DistributionConfig.DefaultCacheBehavior.AllowedMethods.Items,CachePolicy:DistributionConfig.DefaultCacheBehavior.CachePolicyId}' \
  --output json

aws s3api get-public-access-block \
  --bucket "$BUCKET" \
  --region ap-northeast-2
```

최신 조회의 `BlockPublicAcls`, `IgnorePublicAcls`, `BlockPublicPolicy`, `RestrictPublicBuckets`는 모두 true였다.

### 3.2 직접 접근 차단·CloudFront 다운로드·무결성

원본 `020139`에 표시된 검증 명령과 결과다.

```bash
curl -sS -o /dev/null \
  -w 'S3 HTTP %{http_code}\n' \
  "https://${BUCKET}.s3.ap-northeast-2.amazonaws.com/${S3_KEY}"

CF_DOWNLOAD=$(mktemp /tmp/smoke-cloudfront.XXXXXX)
curl -fsS --max-time 30 \
  -w 'CloudFront HTTP %{http_code}\n' \
  "https://${CF_DOMAIN}/${S3_KEY}" \
  -o "$CF_DOWNLOAD" &&
wc -c "$CF_DOWNLOAD" &&
sha256sum "$CF_DOWNLOAD"
```

| 검증 | 실제 결과 |
| --- | --- |
| 인증 없는 S3 직접 URL | HTTP 403 |
| CloudFront HTTPS 다운로드 | HTTP 200 |
| 다운로드 크기 | 189,525bytes |
| 다운로드 SHA-256 | `069a3999ebd30bab566730c80d0e4a8f227250d13634235dcfa0ce3e876a3120` |
| 비교 범위 | 앞서 확인한 온프레미스/EFS/S3/JSP의 동일 첨부 해시와 일치 |

![비공개 S3 직접 접근 403과 CloudFront 다운로드 200·해시 대조](../evidence/1130-cloudfront-s3-access-and-hash-masked.png)

### 3.3 캐시 확인과 업무 앱 적용의 경계

`image(20261130-020155).png`의 동일 객체 3회 요청 결과는 모두 HTTP/2 200이었다. 첫 요청은 `Miss from cloudfront`, 둘째·셋째는 `Hit from cloudfront`였고 `age`는 각각 2와 4였다. 이는 캐시 사용의 실행 근거이며, 정식 성능 개선율·전체 트래픽·장애 복구 보장은 아니다.

```bash
for i in 1 2 3
do
  echo "========== REQUEST $i =========="
  curl -sS -D - -o /dev/null \
    "https://${CF_DOMAIN}/${S3_KEY}" \
    | grep -Ei '^(HTTP/|x-cache:|age:|x-amz-cf-pop:)'
  sleep 2
done
```

[팀 Green 검증 문서](../../cicd/verification/1130-green-functional-check.md)는 `FILE_BASE_URL` 미적용과 EFS 직접 다운로드 유지를 기록한다. 신규 첨부의 예약 동기화 지연 및 최종 `suspend=True` 상태를 고려해, 동기화 재개·실패 시 처리·업무 앱 다운로드 경로를 담당자와 합의한 뒤 운영화해야 한다. 이번 문서 작업으로 값을 변경하지 않았다. **CloudFront HTTPS 성공은 Route 53·ACM·ALB HTTPS 완료와 별개다.**

## 4. Redis 실제 구성과 팀 검증

`image(20261130-080357).png`의 콘솔에서 다음을 확인했다.

| 항목 | 실제 값 |
| --- | --- |
| 엔진·버전 | Redis OSS 7.1.0 |
| 노드 타입 | cache.t3.micro |
| 상태 | 클러스터 Available, primary 노드 1개 Available |
| 샤드·노드 | 각각 1개 |
| 클러스터 모드 | 비활성 |
| Multi-AZ·자동 장애 조치 | 모두 비활성 |
| 전송 중 암호화 | 활성, 모드 Required |
| 저장 중 암호화 | 활성 |

`080513`에는 private data subnets 설명, IPv4, 인증 기본 사용자 액세스 “예”, AWS 소유 암호화 키, 사용자 그룹 없음, SG 1개 연결이 보인다. 콘솔의 “연결된 컴퓨팅 리소스 0”은 해당 관리 기능의 목록이며, 이 숫자만으로 EKS 앱이 Redis에 연결되지 않았다고 판단하지 않는다.

TLS/AUTH의 PING·SET·GET·TTL·DEL, Secret 주입 Pod, 실제 Green 캐시·격리 FALLBACK은 [CI/CD Redis 실제 검증](../../cicd/verification/1130-redis-live-candidate.md)에 기록된 팀원 실행 근거다. 콘솔 구성 화면과 팀원의 실행 검증을 별도 출처로 연결한다. 해당 문서의 AWS 담당자 보고에는 TCP 6379 출발지를 실제 Pod ENI의 EKS SG로 제한했다고 적혀 있지만, 이번 AWS 자료 검토에서 **그 저장된 6379 인바운드 규칙의 원본 화면은 확인하지 못했다.** 이를 별도 콘솔 검증 완료라고 쓰지 않는다.

단일 노드 Redis 자체의 HA를 구축한 것으로 표현하지 않는다. 앱 Fallback의 성공 범위와 실제 Redis 장애·재접속 시험 범위도 위 팀 문서의 제한을 따른다.

동일 구성 범위를 보여 주는 기존 팀 캡처를 재사용하며, AWS 폴더에 같은 화면을 중복 저장하지 않는다.

![팀 저장소의 실제 Redis 단일 노드·암호화 구성 캡처](../../cicd/evidence/2026-11-30/redis/1130-01-elasticache-masked.png)

후속 팀 문서에는 Jenkins #28과 실제 Redis 표본 124/124 성공이 기록되어 있다. 이는 서로 다른 다섯 시험 표본의 합계이며, 정식 OFF 대비 개선율이나 Redis 전체 중단 시험이 아니다. **Blue 운영 유지, Green Redis ON 후보 유지, 자동 운영 전환·자동 배포 재개는 별도 확인 대상**이라는 팀 인계를 따른다. 오전 Green `66d6544` 조회와 이 후속 후보 배포를 같은 상태로 합치지 않는다.

## 5. 임시 RBAC 회수·Secret·Pod ENI

### 5.1 실행 주체를 구분한 회수 확인

`image(20261130-063020).png`는 Terraform 측 `ec2-user` 세션이다. Redis 시험 Pod 조회는 NotFound였고, 다음 임시 RoleBinding·Role 삭제가 실제 성공했다. 이후 목록에는 기존 배포 Role·RoleBinding이 남았다.

```bash
kubectl get pod smoke-redis-check -n notice
kubectl delete rolebinding smoke-redis-exec-binding -n notice
kubectl delete role smoke-redis-exec-role -n notice
kubectl get role,rolebinding -n notice
```

같은 Terraform 세션의 시험 Pod exec `can-i`는 yes/yes였지만, 회수 대상인 Ansible 주체와 다르다. `063355`의 **Ansible `ansadmin` 세션**에서는 STS로 Ansible 역할을 확인한 뒤 다음 순서의 결과가 **no/no/no/no**였다.

```bash
aws sts get-caller-identity

kubectl auth can-i get pods/smoke-redis-check \
  --subresource=exec -n notice
kubectl auth can-i create pods/smoke-redis-check \
  --subresource=exec -n notice
kubectl auth can-i get secrets -n notice
kubectl auth can-i create secrets -n notice
```

같은 캡처 위쪽에는 회수 전의 시험 Pod exec yes/yes와 다른 Pod·전체 Pod exec no/no가 남아 있다. 아래쪽 최신 조회를 회수 이후 상태로 기록하며, 앞선 성공 권한 시험과 섞지 않는다. 이 결과는 **확인한 Ansible 주체와 네 가지 동작의 범위**에 해당한다.

### 5.2 Secret 값 없이 생성 상태 확인

`063020`에는 셸 추적 중지, `umask 077`, 숨김 입력, 메모리 임시파일과 종료 시 정리 절차를 사용한 Secret 생성 명령이 보이며 `secret/smoke-redis-secret created`가 출력됐다. `063040`에서는 타입 Opaque, DATA 1과 **`REDIS_PASSWORD: configured`**가 확인됐다.

비밀값 자체를 출력하거나 공개 저장소에 옮기지 않았다. 키 존재 확인만으로 실제 AUTH 성공·앱 적용까지 확정하지 않는다. 이후 팀원이 수행한 Secret patch·주입 Pod PONG은 위 CI/CD Redis 문서의 별도 실행 이력이다. AWS 측 앞선 생성과 팀원의 후속 변경을 같은 순간의 상태로 취급하지 않는다.

### 5.3 네 개 Pod의 ENI·SG 조회

`063040`과 `063047`의 실제 조회는 당시 앱 Pod 네 개의 IP를 각각 조회해 관련 ENI의 SG를 확인한 것이다. 모두 EKS cluster SG 연결이 보였다. 공개 기록에서 실제 Pod IP, ENI ID, SG ID를 제거한다.

```bash
for POD_IP in $(kubectl get pods -n notice \
  -l app=notice \
  -o jsonpath='{.items[*].status.podIP}')
do
  aws ec2 describe-network-interfaces \
    --region ap-northeast-2 \
    --filters Name=addresses.private-ip-address,Values="$POD_IP" \
    --query 'NetworkInterfaces[].{ENI:NetworkInterfaceId,Groups:Groups[].{Name:GroupName,ID:GroupId}}' \
    --output json
done
```

실제 SG 연결 확인은 인계 설계와 대조할 근거다. 특정 DB·Redis 포트의 허용 규칙 및 연결 성공을 ENI 목록만으로 대신 입증하지 않는다.

## 6. 관리 SG와 남은 IAM 권한

| 원본 | 확인한 저장 상태 | 남은 확인 |
| --- | --- | --- |
| `image(20261130-080731).png` | Terraform SG 인바운드 1개, SSH TCP 22, 단일 관리 출발지 /32 | 새 SSH 세션 접속 시험 |
| `image(20261130-080938).png` | Jenkins SG 인바운드 2개, TCP 22·8080, 같은 단일 관리 출발지 /32 | 승인된 경로에서 신규 SSH·Jenkins 접속 시험 |
| `image(20261130-081010).png` | `echo "$SSH_CONNECTION"`에 현재 세션의 연결 정보 표시 | 기존 세션 정보이며 규칙 변경 후 신규 연결 성공의 증거는 아님 |
| `image(20261130-081226).png` | Terraform 역할에 사용자 관리 정책과 **AdministratorAccess** 부착, `PermissionsBoundary=null` | 역할 정책 축소 및 영향 검증 |

실제 /32 주소는 공개하지 않는다. 관리 SG가 저장된 제한 상태인 것은 확인했으나, 전체 IAM 최소 권한 작업이 완료됐다고 기록하지 않는다. `081226`의 역할 조회는 다음 명령의 결과다. 역할 이름도 공개 예시에서는 변수로 분리했다.

```bash
aws iam list-attached-role-policies \
  --role-name "$TERRAFORM_ROLE_NAME" \
  --output table \
  --no-cli-pager

aws iam list-role-policies \
  --role-name "$TERRAFORM_ROLE_NAME" \
  --output table \
  --no-cli-pager

aws iam get-role \
  --role-name "$TERRAFORM_ROLE_NAME" \
  --query 'Role.{Name:RoleName,PermissionsBoundary:PermissionsBoundary}' \
  --output json \
  --no-cli-pager
```

전체 IAM 정책 JSON 전문과 EKS Access Entry 최종 목록은 이번 원본 범위에서 확보하지 못했다. 캡처 일부나 어시스턴트 제안으로 새 정책 파일을 만들어 실제 적용본처럼 게시하지 않는다. 팀원의 Redis 검증 문서에 남은 개인 IAM 임시 SecretAdmin 회수 여부 역시 별도 확인 항목이다.

**Ansible 역할의 임시 Kubernetes Role/RoleBinding 회수 성공과 개인 IAM 주체의 임시 AmazonEKSSecretAdminPolicy 회수 미확인은 서로 다른 주체·권한 계층의 항목이다.** 전자의 `can-i no` 결과로 후자까지 회수됐다고 판단하지 않는다.

## 7. 다음 작업과 인계

1. **이우빈 ↔ CI/CD:** CloudFront의 운영 적용 조건을 맞춘다. S3 CronJob 재개, 새 첨부의 반영 지연과 실패 시 처리, `FILE_BASE_URL` 적용·복귀 순서를 확인한다.
2. **이우빈 ↔ CI/CD·서버:** Redis의 저장된 TCP 6379 출발지 규칙을 실제 Pod ENI의 SG와 대조한다. 팀의 TLS/AUTH·캐시 결과와 콘솔 구성을 연결하되 단일 Redis의 HA 완료로 표현하지 않는다.
3. **이우빈:** Terraform AdministratorAccess 잔여와 임시 개인 IAM/EKS 접근 항목을 실제 정책 목록으로 검토한다. 필요한 동작과 영향 범위를 정한 뒤 권한을 축소하고 재검증한다.
4. **이우빈:** 관리 SG 변경 후 승인된 /32에서 새 SSH·Jenkins 연결을 검증한다. 기존 세션 변수 출력만으로 연결 시험을 끝내지 않는다.
5. **이우빈 ↔ CI/CD:** 서비스 도메인·ACM·ALB HTTPS를 완료하면 리스너·전환 권한을 다시 대조한다. CloudFront 기본 도메인의 HTTPS 성공과 분리한다.
6. **이우빈 ↔ 팀:** 별도 합의한 워커 중단·ASG 대체·연속 요청·모니터링 시험을 수행하고 관측 범위를 기록한다. 현재 정상 노드·대시보드 상태로 장애 복구 시간을 추정하지 않는다.
