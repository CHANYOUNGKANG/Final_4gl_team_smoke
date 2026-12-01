# 2026-12-01 — ALB HTTPS와 Descheduler 접근 권한 인계

담당: **이우빈 · AWS**. 작업일은 한국시간 12/1(DAY4)이다. 사용자 대화의 실행 결과, 실제 첨부 캡처와 [CI/CD 담당의 직접 검증](../../cicd/verification/1201-https-handoff.md)을 대조했다. 이 문서 게시 과정에서 AWS 설정이나 실제 배포를 변경하지 않았다. [출처·시각·확보 범위](../verification/1201-source-index.md) · [공용 아키텍처](../../docs/architecture/README.md) · [IP·통신 설계](../../docs/architecture/ip-plan.md).

## 목적과 실제 구성

Notice 서비스의 공인 인증서와 HTTPS 접속 경로를 확인하고, CI/CD가 제어해야 할 listener 및 Descheduler 권한의 범위를 인계한다. 공개 서비스 주소는 기존 팀 문서에 공개된 `notice.smokess.men`을 사용한다. 관리 주소·계정 ID·리소스 ARN·쿠키는 공개하지 않는다.

실제 DNS는 **Cloudflare의 부모 도메인 → Route 53의 notice 하위 영역 NS 위임 → ALB**다. 공용 도식의 Route 53 설명을 부모 영역까지 모두 Route 53인 것으로 해석하지 않는다. 기존 공용 설계 자체는 바꾸지 않고 [Issue #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)에 실제 구성과 인계 차이를 기록한다. 파일 배포용 CloudFront와 Notice ALB의 TLS는 서로 다른 검증이다.

```mermaid
flowchart TD
  D["공개 Notice 도메인"] --> H["ALB HTTP 80"]
  H -->|301| T["ALB HTTPS 443 · ACM"]
  D --> T
  T --> B["Blue / Green 대상 그룹"]
  B --> E["EKS 앱 · 두 AZ"]
```

이 도식은 당일 확인된 요청 경로를 설명한다. 실제 DNS·AWS 리소스 ID나 전체 네트워크 설계를 새로 정의하지 않는다. 서비스 포트와 논리 이름은 기존 팀 구성에 맞춘다.

| 환경·주체 | 확인한 범위 |
| --- | --- |
| 리전 | ap-northeast-2 |
| 인증서 | ACM, 공개 서비스 이름, RSA 2048, `발급됨` |
| 사용자 실행 위치 | 관리 EC2의 `ec2-user` 셸; 실제 관리 주소 제거 |
| 앱·공통 버전 | 기존 JSP `notice.war`, Java 17/Tomcat 10.1, linux/amd64 유지. 당일 자료 없이 설치 버전을 새로 추정하지 않음 |
| 팀원 검증 | Ansible `ansadmin`, Jenkins VERIFY. 이우빈 개인의 전체 CI/CD 구현 실적으로 바꾸지 않음 |

## 실제 확인 순서와 증명 범위

1. 「도메인 구매 연결 방법」 관련 당일 검색에서 11:38:01 KST에 부모 도메인·서비스 주소를, 11:59:05에 서울 ACM `ISSUED` 및 당시 HTTP80의 Blue100/Green0 결과를 회수했다. 캡처의 ACM 화면 갱신 시각은 **11:55:13**, 첨부 업로드는 **11:55:36 KST**다. 당시 `사용 중: 아니요`를 이후 연결 완료 상태로 바꾸지 않는다.
2. HTTP listener 추가·HTTPS listener 편집 화면은 **설정 입력 화면**이다. 선택한 TLS 정책이나 전달 비율을 저장된 최종 상태라고 단정하지 않는다. 최종 동작은 아래 터미널 응답과 팀원의 실제 listener 조회로 확인한다.
3. 12:15:54–12:16:07 KST의 실제 응답에서 HTTPS `HTTP/2 200`, HTTP `301`과 `Location: https://notice.smokess.men:443/`, 리다이렉트를 따른 최종 `200`을 확인했다. `openssl`의 호스트명·인증서 검증은 **`Verify return code: 0 (ok)`**였다. `curl -k`로 인증서 오류를 무시한 결과가 아니다.
4. 12:47 후속 캡처에서 `/health`와 `/notices`가 HTTPS200이었다. 15:18 후속 화면에서도 두 경로 200, Blue·Green 각 2/2, 슬롯별 두 AZ 분산을 확인했다. 장시간의 모든 응답이나 실제 배포 중 무중단을 이 단일 조회로 보장하지 않는다.
5. CI/CD 담당의 15:21 실제 조회는 HTTP301·HTTPS200·버전·공지 목록과 ALB443 Blue100/Green0를 확인했다. 15:26 Ansible VERIFY 및 15:42:36–15:42:58 Jenkins VERIFY는 각 슬롯 Ready2/Healthy2와 검사 성공을 남겼다. **VERIFY는 라우팅이나 Deployment를 변경하지 않는 모드**다.

### 원본 화면에서 확인한 명령

아래는 첨부 터미널에 실제 나타난 명령이다. 공개 화면의 세션 쿠키는 제거했다. 새로 실행한 출력이나 재현용 예상 출력은 섞지 않는다.

```bash
curl -I https://notice.smokess.men
curl -I http://notice.smokess.men
curl -IL http://notice.smokess.men
openssl s_client \
  -connect notice.smokess.men:443 \
  -servername notice.smokess.men \
  -verify_hostname notice.smokess.men \
  -verify_return_error </dev/null 2>&1 \
  | grep "Verify return code"
```

![ACM 발급 확인](../evidence/1201-acm-issued-masked.png)

**그림 1 — 인증서 발급.** RSA 2048과 발급 상태를 증명한다. 이 캡처 단독으로 ALB 연결을 증명하지 않는다.

![HTTP301·HTTPS200·TLS 검증](../evidence/1201-alb-https-redirect-tls-masked.png)

**그림 2 — 실제 TLS 접속.** HTTP→HTTPS 전환과 인증서 검증 성공을 보여 준다. 앱 버전 전환·자동 롤백 시험과 구분한다.

## 오류와 최신 상태

- 팀원이 부모 도메인과 서비스 하위 도메인을 혼동한 조회에서 DNS A 없음·인증서 호스트명 불일치(curl60)를 관찰했다. 올바른 서비스 이름으로 검증한 후 성공했다. 상세 명령과 실행 주체는 [팀 HTTPS 인계](../../cicd/verification/1201-https-handoff.md)에 있으며 중복 원문을 만들지 않는다.
- 사용자 오전 캡처의 `DescribeListeners` ValidationError는 `A load balancer ARN must be specified`다. IAM 권한 거부로 기록하지 않는다. 오후 팀원의 저장된 listener 조회 결과와 별도로 보존한다.
- 로컬 루프백의 의도한 POST500과 검사기 실패 탐지는 운영 HTTPS 장애가 아니다. [오전 오류·워커·재분산 상세](../operations/1201-worker-and-descheduler.md)에 원래 경과를 남긴다.

## 17:00:35 KST 권한 확인 — 실제 주체와 모의 검사 구분

Personal Context로 회수한 당일 사용자 메시지는 `ec2-user` 셸에서 **`--as=smoke-rbac-check --as-group=smoke-deployers`**를 사용한 RBAC 검사다. 허용 7/7 `yes`, 불필요 권한 3/3 `no`라는 결과를 확인했다. 이는 지정 그룹의 impersonation 검사이며 **Ansible EC2 인스턴스 역할로 로그인해 직접 실행한 성공 증거가 아니다**.

같은 메시지에서 `smoke-ansible-role`의 IAM policy simulation은 HTTPS443 `ModifyListener=allowed`, HTTP80 `implicitDeny`와 **`MissingContextValues: aws:RequestedRegion`**을 반환했다. 지역 context 누락이 있는 상태에서 HTTP80의 거부가 의도한 리소스 제한을 완전히 증명한다고 판단하지 않는다. 시뮬레이터 결과는 실제 `ModifyListener` API 실행 성공과도 구분한다.

팀 문서의 15:55 Ansible CronJob/PDB `Forbidden`은 앞선 상태다. 17:00 그룹 검사로 후속 진전은 기록하되, 실제 Ansible 주체의 재검증까지 완료했다고 갱신하지 않는다. 검색에서 회수된 Role/RoleBinding 전문은 일부만 반환되어 **실제 실행 파일처럼 완성해 저장하지 않았다**. 세부 명령 목록을 이전 어시스턴트 설명만으로 원문 로그로 만들지 않는다.

## 미완료·인계 및 다음 순서

1. 실제 Ansible 주체와 현재 인스턴스 역할을 확인하고 필요한 CronJob·Job·PDB 권한을 재검증한다. IAM simulator는 `aws:RequestedRegion`을 포함해 허용·거부 범위를 대조한다.
2. CI/CD와 공유 lock, 기존 suspend 상태 보존, 진행 중 Job 대기, 배포 후 상태 복원을 연결한다. 팀 문서에 제시된 흐름은 설계이며 구현·실행 완료로 쓰지 않는다.
3. 현재 HTTPS443 경로에서 실제 버전 전환과 실패 후 자동 롤백을 실행하고, 동일 시험의 버전·요청 실패 수·복귀 결과를 수집한다. 11/30의 HTTP 전환·복귀는 당시 실제 성공으로 보존한다.
4. 개인 임시 SecretAdmin·Terraform AdministratorAccess 정리, Metrics API, 비용 경보 수신·비용 기준, FILE_BASE_URL·Redis 운영 전환은 각각 최신 실측에 따라 이어 확인한다.

HTTPS·TLS 구성과 VERIFY 성공은 오늘의 실제 성과다. 그러나 **현재 HTTPS 전환·복귀 전체 검증이 남아 AWS2는 구현 1점으로 유지**한다. 점수와 근거는 [DAY4 감사](../../docs/progress/1201-aws-evidence-audit.md)에서 확인한다.
