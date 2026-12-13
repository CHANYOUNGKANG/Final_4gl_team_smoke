[![SMOKE · KDT Final Project](docs/images/team-smoke-cover.svg)](https://chanyoungkang.github.io/Final_4gl_team_smoke/)

<div align="center">

# SMOKE | 온프레미스에서 AWS로

**DevOps 기반 고가용성 인프라 구축 · 클라우드 이관 · CI/CD · 통합 운영 및 성능 검증**

4세대아카데미 K-Digital Training 최종 프로젝트 · 3조 스모크 · 최종 결과물  
2026.11.21 – 2026.12.09 (프로젝트 기간)

[![YouTube](https://img.shields.io/badge/YouTube-Final_Demo-red?logo=youtube&logoColor=white)](https://www.youtube.com/watch?v=oy39zR8fQdY)
[![AWS](https://img.shields.io/badge/AWS-Cloud-FF9900)](#시스템-아키텍처)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-EKS-326CE5?logo=kubernetes&logoColor=white)](#aws-클라우드-및-데이터-이관)
[![Jenkins](https://img.shields.io/badge/Jenkins-CI%2FCD-D24939?logo=jenkins&logoColor=white)](#cicd-및-배포-안정성)

</div>

<p align="center"><a href="https://chanyoungkang.github.io/Final_4gl_team_smoke/"><strong>🌐 프로젝트 포트폴리오</strong></a> · <a href="https://chanyoungkang.github.io/Final_4gl_team_smoke/showcase.html#architecture">인터랙티브 아키텍처</a> · <a href="https://chanyoungkang.github.io/Final_4gl_team_smoke/demo/index.html">배포 시뮬레이터</a> · <a href="https://www.youtube.com/watch?v=oy39zR8fQdY">전체 시연 영상</a></p>

<p align="center"><a href="#시스템-아키텍처">시스템 설계</a> · <a href="#팀-구성-및-역할">팀 구성</a> · <a href="#통합-운영-및-성능-검증">성능 개선</a> · <a href="#결과물-및-저장소-안내">기술 문서</a></p>

## 주요 검증 성과

| 검증 항목 | 실측 결과 |
| --- | --- |
| HTTPS 전환·복귀 | **698/698** 요청 성공 (세 번의 별도 시험 표본 합계) |
| 신규 버전 전환 확인 | **23.55초** |
| 자동 롤백 확인 | **25.09초** (합성 실패 시험) |
| 1,000 VU HTTP 503 | **4,618건 → 0건** |
| P95 응답시간 | **1,550 → 200.73ms (87.05% 감소)** |
| 1,500 VU 조회 시험 | **60초 통과**, 83,125/83,183 HTTP 200, 1,363.49 RPS |
| 데이터 이관 | 게시글 14건 · 첨부 정보 1건 · 문의 6건 대조 |
| 공개 첨부파일 무결성 | 원본·다운로드 189,525 bytes 및 SHA-256 일치 |

전환·복귀 확인 시간은 전체 배포 시간이 아니다. 부하 시험은 캐시 활성화 공지 목록 GET 단기 시나리오이며 VU는 실제 사용자 수가 아니다.

## 최종 프로젝트 통합 시연 영상

[![SMOKE 최종 프로젝트 통합 시연 영상](https://img.youtube.com/vi/oy39zR8fQdY/hqdefault.jpg)](https://www.youtube.com/watch?v=oy39zR8fQdY)

**[▶ YouTube에서 전체 영상 시청 (17분 49초)](https://www.youtube.com/watch?v=oy39zR8fQdY)**

실제 시연 화면과 내레이션을 통해 설계, 구현, 검증 과정을 확인할 수 있다.

| 챕터 | 내용 |
| --- | --- |
| [00:00](https://www.youtube.com/watch?v=oy39zR8fQdY&t=0s) | 프로젝트 소개 |
| [01:53](https://www.youtube.com/watch?v=oy39zR8fQdY&t=113s) | 온프레미스 서버 및 서비스 구축 |
| [04:56](https://www.youtube.com/watch?v=oy39zR8fQdY&t=296s) | 네트워크 및 AWS 클라우드 인프라 |
| [07:36](https://www.youtube.com/watch?v=oy39zR8fQdY&t=456s) | CI/CD 및 운영 자동화 |
| [12:37](https://www.youtube.com/watch?v=oy39zR8fQdY&t=757s) | 공동 부하 테스트 및 성능 검증 |

## 인터랙티브 프로젝트 자료

| 자료 | 내용 | 바로가기 |
| --- | --- | --- |
| 프로젝트 아키텍처 대시보드 · 이준호 | 시나리오, 전체 구성도, 요구사항, 팀 인계 및 프로젝트 설계 자료 | [웹에서 열기](https://chanyoungkang.github.io/Final_4gl_team_smoke/showcase.html#scenario) · [HTML 원본](docs/showcase.html) |
| Blue/Green 배포 시뮬레이터 · 강찬영 | 후보 검증, 정상 전환, 실패 시 자동 롤백 흐름 | [웹에서 열기](https://chanyoungkang.github.io/Final_4gl_team_smoke/demo/index.html) · [오프라인 소스](docs/demo/) |

아키텍처 대시보드는 Claude Artifact를 GitHub Pages에 배포한 정적 보존본이다. 내부 체크리스트와 비용 기록은 브라우저별 로컬 저장이며, 기존 설계 및 발표 준비 당시 내용은 최종 실측 결과와 구분한다. 최종 프로젝트 결과는 이 README와 통합 시연 영상을 기준으로 한다.

## 프로젝트 개요

기존 공지·자료실 서비스의 비정상 접근, 디스크 부족, 단일 서버 장애 및 배포 중단 위험을 해결하기 위해 온프레미스 환경을 재정비하고 AWS로 이관했다. 제한된 인프라 비용 안에서 운영 버전을 보호하는 배포 구조, 데이터 무결성 검증, 통합 운영 알림과 부하 시험 기반 개선을 구현했다.

| 문제 | 설계 및 구현 |
| --- | --- |
| 기존 서버의 접근 통제 및 관리 | Linux 3대 중앙 관리, SSH 정책, 중앙 로그, 백업·복구 |
| 단일 서버 의존 및 이관 위험 | 2AZ EKS, RDS·EFS·S3, 원본 대조 |
| 수동 배포와 복구 지연 | Jenkins·Ansible·Blue/Green, 운영 승인, 자동 복귀 |
| 운영 정보의 분산 | 서버·AWS·CI/CD 알림을 Slack 공용 채널로 통합 |
| 고부하 HTTP 503 | k6·CloudWatch·코드 대조, 연결 구조 개선 및 재검증 |

## 팀 구성 및 역할

| 담당 | 주요 수행 내용 |
| --- | --- |
| [**이준호 · Linux / Server**](server/) | Linux·메일 서버, Ansible, 계정·SSH·로그, 백업·복구, 애플리케이션, 모니터링 및 원본 검증 |
| [**이우빈 · Network / AWS**](aws/) | GNS3 개발망·방문자망 분리, AWS 인프라·이관, 워커 교체 및 Pod 재분산, CloudWatch·비용 관리 |
| [**강찬영 · Team Leader / CI/CD**](cicd/) | CI/CD 설계·구축, Blue/Green 전환·자동 롤백, 배포 충돌 방지, Redis 캐시·Fallback, 부하 시험 제안·설계·분석·재배포·재검증 |
| **팀 공동** | Slack 통합 운영 알림, 연결 구조 개선, 성능 및 안정성 검증 |

## 시스템 아키텍처

[![SMOKE 최종 아키텍처 — 서비스 요청 · CI/CD · 이관 · 통합 알림 흐름 애니메이션](docs/images/final-architecture-flow.svg)](https://chanyoungkang.github.io/Final_4gl_team_smoke/showcase.html#architecture)

**[▶ 인터랙티브 전체 구성도 열기](https://chanyoungkang.github.io/Final_4gl_team_smoke/showcase.html#architecture)** · [SVG 원본](docs/images/final-architecture-flow.svg) · [프로젝트 시나리오](https://chanyoungkang.github.io/Final_4gl_team_smoke/showcase.html#scenario) · [요구사항 명세서](https://chanyoungkang.github.io/Final_4gl_team_smoke/showcase.html#srs)

움직이는 선은 서비스 요청(파랑), 배포(보라), 데이터·첨부(주황), 운영 알림(초록)의 논리 흐름을 표현한다. 실시간 운영 상태가 아닌 최종 구성의 설명용 애니메이션이다. 그림을 클릭하면 전체 대시보드가 열린다.

### 설계·검증 문서 바로가기

| 구분 | 문서 |
| --- | --- |
| Linux 서버 | [서버 3대 재구축 가이드](server/docs/1127-rebuild-guide.md) · [서버 운영 기록](server/README.md) |
| AWS 및 이관 | [RDS·EFS·S3 원본 대조](aws/migration/1127-source-and-target-evidence.md) · [워커 교체·Pod 재분산](aws/operations/1201-worker-and-descheduler.md) |
| CI/CD | [HTTPS 전환·자동 롤백 검증](cicd/verification/1202-final-release.md) · [배포 시뮬레이터 (GitHub Pages)](https://chanyoungkang.github.io/Final_4gl_team_smoke/demo/index.html) |
| 성능 검증 | [503 장애 분석 및 개선 결과](cicd/verification/1202-performance-final.md) · [성능 실측 CSV](cicd/verification/1202-performance-observed.csv) |
| 통합 운영 | [Slack 알림 구축](server/docs/1130-slack-alerts-guide.md) · [AWS 비용 관리](aws/operations/1202-cost-monitoring.md) |

<details>
<summary>Mermaid 논리 구성도 펼치기</summary>

```mermaid
flowchart LR
    subgraph ON["On-premises"]
      MG["관리 서버: Ansible · 로그 · 모니터링"]
      WEB["웹 서버: Nginx · Tomcat · Mail"]
      DATA["데이터 서버: MariaDB · NFS · 백업"]
      WEB --> DATA
      MG -.-> WEB
      MG -.-> DATA
    end
    DEV["GNS3 개발망"] --> GH["GitHub"]
    GH --> J["Jenkins: Test · Build · Docker"]
    J --> ECR["Amazon ECR"]
    J --> AN["Ansible: 운영 승인 후 배포"]
    subgraph AWS["AWS 서울 리전 · 2AZ VPC"]
      ALB["ALB HTTPS"]
      B["EKS Blue · Pod 2개"]
      G["EKS Green · Pod 2개"]
      DB["RDS MariaDB"]
      CACHE["ElastiCache Redis"]
      EFS["EFS"]
      S3["Private S3"]
      CW["CloudWatch"]
      ALB --> B & G
      B & G --> DB & CACHE & EFS
    end
    ECR -.-> B & G
    AN -.-> B & G
    AN -. 전환 및 복귀 .-> ALB
    DATA -. 이관 .-> DB & S3
    USER["사용자"] --> DNS["Route 53"] --> ALB
    USER --> CF["CloudFront"] --> S3
    MG --> SL["Slack 통합 운영 알림"]
    J --> SL
    CW --> SL
```

최종 발표 기준 논리 구성도. ALB HTTPS는 ACM 인증서를 사용한다. Blue/Green은 동시에 준비하되 운영 트래픽은 한 슬롯에 전달한다. RDS·EFS·Redis 공유 및 S3 다운로드 경로를 구분한다.

</details>

## Linux 서버 및 사내 개발망

### Linux 서버 — 이준호

- 관리·웹·데이터 서버 3대 분리, Ansible 공통 설정 적용 및 실패 0 확인.
- SSH root 원격 로그인 제한, 중앙 로그, LVM·NFS, MariaDB, Nginx·Tomcat, Postfix/Dovecot/Roundcube.
- DB·첨부 백업 및 복구 검증, Prometheus/Grafana 상태 감시.
- 이관 원본의 게시글·첨부·문의 대조 기준 확보.

[서버 구축 기록](server/README.md) · [재구축 가이드](server/docs/1127-rebuild-guide.md) · [서버 검증 자료](server/verification/)

### 사내 개발망 — 이우빈

- GNS3 개발망·방문자망 VLAN 분리, 게이트웨이 설정.
- 방문자망의 개발망 접근 차단 및 게이트웨이 연결 확인.
- ASAv PAT를 통한 GitHub 접속, Fedora에서 시험 브랜치 전송 및 커밋 일치 확인.

최종 발표의 실제 검증 범위만 기록한다. 기존 설계안 전체를 완료 성과로 주장하지 않는다.

## AWS 클라우드 및 데이터 이관

- 두 가용 영역 VPC 및 EKS, Route 53·ACM·ALB HTTPS, ECR.
- MariaDB → RDS 이관, EFS 양쪽 슬롯 공유, Private S3·CloudFront 다운로드 검증.
- 이관 당시 게시글 14건, 첨부 정보 1건, 문의 6건 대조.
- ASG 워커 교체 후 Pod 편중 발견, Descheduler 및 PDB로 두 워커에 Pod 2개씩 재분산.
- 운영 DB 유지 상태에서 별도 RDS 시점 복원, S3 시험 파일 이전 버전 복구.
- CloudWatch 경보 7개 및 비용 알림 구성.

| 시험 | 관찰 결과 |
| --- | --- |
| 워커 교체 | 신규 노드 Ready 38초, 기존 노드 목록 제외 95초 |
| HTTPS 연속 조회 | 294/294 성공 (교체 대상 앱 Pod 없음, 기존 노드 제외 전 표본 종료) |
| RDS PITR | 별도 인스턴스 Available 12분 35초 (전체 서비스 RTO 아님) |
| 공개 첨부파일 | 189,525 bytes · SHA-256 일치 |
| 별도 저장소 시험 | EFS 양쪽 슬롯 해시 일치, S3 직접 요청 403 / CloudFront 200 |

[AWS 구축 기록](aws/README.md) · [이관 증빙](aws/migration/1127-source-and-target-evidence.md) · [첨부 다운로드 대조](aws/operations/1203-public-download-recheck.md) · [워커·재분산](aws/operations/1201-worker-and-descheduler.md) · [저장소·복구](aws/operations/1202-storage-and-recovery.md)

## CI/CD 및 배포 안정성

배포 자동화뿐 아니라 잘못된 변경이 운영 서비스에 영향을 주지 않도록 검증과 복귀 경로를 확보했다.

```mermaid
flowchart LR
    A["GitHub main · Poll SCM"] --> B["Jenkins · Maven 테스트 · WAR"]
    B --> C["Docker 이미지"]
    C --> D["ECR · digest"]
    D --> E["운영자 승인"]
    E --> F["Ansible · EKS 후보 배포"]
    F --> G{"후보 검증"}
    G -->|실패| H["기존 운영 슬롯 유지"]
    G -->|성공| I["ALB HTTPS 전환"]
    I --> K{"운영 응답 검증"}
    K -->|성공| L["배포 완료"]
    K -->|실패| M["이전 슬롯 자동 복귀"]
```

- GitHub 변경 2분 주기 확인, 테스트 실패 시 다음 단계 차단.
- 커밋·WAR SHA-256·이미지 revision·ECR digest·운영 health 응답 연결.
- 운영 승인 후 후보 검사·전환·실패 시 복귀 자동화.
- 배포 중 Descheduler 재배치 충돌 방지: 공유 lock, 일시 중지, 원래 상태 복원.
- 최소 권한: Ansible RBAC 허용 7·거부 3, ALB HTTPS 리스너 변경 권한 검증.
- CI #50 Maven 테스트 25/25 및 운영 커밋 확인.

### Blue/Green 실환경 검증

[![Blue/Green 전환 및 복귀 설계 애니메이션](docs/images/blue-green-flow.gif)](https://chanyoungkang.github.io/Final_4gl_team_smoke/demo/index.html)

[배포 설계 시뮬레이터](https://chanyoungkang.github.io/Final_4gl_team_smoke/demo/index.html) · [오프라인 시뮬레이터](docs/demo/) · [실측 로그](cicd/verification/1202-final-release.md)

| 시험 | 전환 확인 | 복귀 확인 | HTTPS 요청 |
| --- | ---: | ---: | ---: |
| 롤백 시험 1 | 22.52초 | 25.02초 | 270/270 |
| Descheduler 통합 롤백 | 23.38초 | 25.09초 | 274/274 |
| 신규 이미지 전환 | 23.55초 | — | 154/154 |
| 합계 | — | — | **698/698** |

### Redis Cache-Aside / RDS Fallback

반복 조회의 DB 부담을 줄이기 위해 Redis를 도입하되 RDS를 원본으로 유지했다. HIT는 캐시로 응답하고 MISS는 RDS 조회 후 캐시를 채운다. Redis 연결 오류 시 RDS로 우회한다.

11/30 후보 환경에서 캐시 HIT 100/100, 격리 연결 오류 Fallback 4/4, 정상 설정 Pod HIT 4/4 확인. 전체 Redis 장애 시험은 아니다.

[CI/CD 구축 기록](cicd/README.md) · [Redis 후보 검증](cicd/verification/1130-redis-live-candidate.md)

## 통합 운영 및 성능 검증

### Slack 통합 운영 알림

| 영역 | 알림 |
| --- | --- |
| Linux / 애플리케이션 | Grafana 장애·부하·복구, 백업 결과, 홈페이지 문의 |
| AWS | CloudWatch → SNS → Amazon Q Developer → Slack, 비용 리포트 |
| CI/CD | Jenkins 배포·전환·롤백 결과 |

문의는 DB에 먼저 저장한 뒤 알림을 전송한다. 비용 리포트는 4시간 주기로 구성하고 실제 수신 화면을 확인했다. 모든 예약 실행이 검증된 것은 아니다.

[서버 알림 기록](server/docs/1130-slack-alerts-guide.md) · [AWS 비용·알림 기록](aws/operations/1202-cost-monitoring.md)

### 고부하 장애 분석 및 개선

배포·기능 검증만으로 운영 가능성을 판단할 수 없다고 보고 k6로 단계별 시험을 수행했다. 300 VU까지 통과했지만 1,000 VU에서 약 12초 만에 중단됐다.

CloudWatch·DB 설정·Pod 로그·소스 코드를 대조해 DB 연결 한도 문제를 확인했다. Redis 풀 대기 초과까지 장애로 처리하는 기존 Fallback과 요청별 신규 DB 연결 구조가 문제를 키웠을 가능성이 주요 가설이었다. Redis 풀 포화 자체는 직접 계측하지 못했다.

![연결 구조 개선 AS-IS / TO-BE](cicd/evidence/1202-pool-architecture.svg)

| 개선 전 | 개선 후 |
| --- | --- |
| Redis 연결 풀 8개 | 32개 |
| 풀 포화도 장애로 처리 | 포화와 실제 연결 오류 구분 |
| DriverManager 요청별 새 연결 | HikariCP 연결 재사용 |
| 애플리케이션 풀 제한 없음 | 개선 코드 기준 Pod당 최대 4개 |
| DB 예외 기록 부족 | 민감값 제거 DB 오류 요약 로그 |

**협업:** 강찬영 — 시험 설계·실행·분석·개선 협의·배포·재검증 / 이우빈 — CloudWatch·DB 한도 및 인프라 지표 확인 / 이준호 — [PR #63](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/63) 애플리케이션 코드 개선 및 테스트.

### 개선 결과

![최종 성능 비교 그래프](cicd/evidence/1202-performance-final.svg)

| 지표 | 개선 전 1,000 VU | 개선 후 1,000 VU |
| --- | ---: | ---: |
| HTTP 503 | 4,618 | **0** |
| 전체 실패율 | 68.66% | **0.0109%** |
| P95 | 1,550ms | **200.73ms** |
| 시험 결과 | 약 12초 중단 | **60초 완료** |
| 워커 및 Pod CPU | t3.medium 2대 · 500m | **동일 유지** |

개선 후 전체 실패는 6건(502 1건, 응답 미수신 5건)이다. CPU Limit 500m/1,000m 비교에서 뚜렷한 개선이 관측되지 않아 500m를 유지했다. 워밍업 차이 등 시험 한계가 있다.

| 추가 시험 | 결과 |
| --- | --- |
| 1,500 VU | 60초 통과, 성공률 99.93%, P95 198.08ms |
| 2,000 VU | 실패율 3.55%로 약 12초 자동 중단, 응답 미수신 636건 |

1,500 VU는 이번 조회 시험의 최고 통과 규모이며 최대 수용량이나 장시간 SLA가 아니다. 2,000 VU 응답 미수신 원인은 미확정이다.

[상세 분석 및 실측](cicd/verification/1202-performance-final.md) · [실측 CSV](cicd/verification/1202-performance-observed.csv) · [증빙 색인](cicd/evidence/1202-afternoon-screenshot-index.md)

## 기술 스택

| 영역 | 기술 |
| --- | --- |
| Linux / 서버 | Rocky Linux, Ansible, Nginx, Tomcat, MariaDB, NFS, LVM, Postfix, Dovecot, Roundcube |
| 네트워크 | GNS3, Fedora, ASAv, VLAN, PAT |
| AWS | VPC, EC2, EKS, ALB, ASG, RDS, EFS, S3, CloudFront, Route 53, ACM, ElastiCache, ECR, IAM |
| CI/CD | GitHub, Jenkins, Maven, Docker, Ansible, Kubernetes, Blue/Green |
| 운영 / 성능 | Prometheus, Grafana, CloudWatch, SNS, Amazon Q Developer, Lambda, EventBridge, Slack, k6, HikariCP |

## 회고 및 향후 개선 방향

**[강찬영 · 개인 프로젝트 회고 및 확장 설계 제안](docs/retrospectives/chanyoung-kang/README.md)** — 팀 리더 관점에서 실제 성과, 기술적 한계, 향후 고가용성·자동 확장·성능 개선 로드맵을 정리한 개인 기록.


프로젝트 최종 결과물을 완성했으며, 아래는 운영 환경으로 확장할 때의 개선 과제다.

- 배포 슬롯 간 환경 변수 정합성 자동 검사 및 신규 Pod 워밍업.
- HikariCP·Redis 풀·Tomcat 스레드·CPU throttling 세부 지표 수집.
- 2,000 VU 응답 미수신 원인 분리, 장시간 및 혼합 요청 시험.
- 강제 종료 이후 배포 보호 상태 복원 실환경 검증.

구축 성공과 운영 안정성을 구분하고, 자원 증설보다 원인 분석을 우선하며, 같은 조건에서 개선 효과를 확인했다. 성공한 결과뿐 아니라 검증의 한계도 남긴다.

## 결과물 및 저장소 안내

**[제출 자료 아카이브](docs/submissions/README.md)** · [6일간 의사결정 및 트러블슈팅 기록](docs/submissions/meeting-decisions.md) — 수행계획서, 중간점검, 발표 자료 및 회의록의 제출본 대조와 공개용 기록.

| 경로 | 내용 |
| --- | --- |
| [server/](server/) | 서버·애플리케이션·백업 및 검증 |
| [aws/](aws/) | 클라우드 인프라·이관·운영 검증 |
| [cicd/](cicd/) | Jenkins·Docker·Ansible·Kubernetes·배포·성능 |
| [app/](app/) | 공지 서비스 소스 |
| [docs/presentation/](docs/presentation/) | 시연 영상 및 발표 증빙 |
| [docs/daily/](docs/daily/) | 작업일지 및 과거 기록 |
| [docs/delivery/](docs/delivery/) | 기존 수행계획 및 시연 기록 |

기존 계획과 공식 집계는 역사적 기록으로 보존한다. [공식 진행률 기록](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1) · [집계 기준](docs/progress/README.md). 최초 계획 기준 집계는 최종 3인 발표 범위의 완료율이나 개인 기여도를 뜻하지 않는다.

## 팀 보안 규칙

이 공개 저장소에 작업하는 팀원과 AI 도구는 코드 작성, 작업일지 정리, 캡처·PPT 제작을 시작하기 전에 이 규칙을 읽고 적용한다. 새 ChatGPT·Claude 세션에서도 저장소의 최신 README를 먼저 확인한다. 개인 작업 브랜치, 커밋, PR·이슈와 댓글, Actions 로그·아티팩트, 시연 자료에도 같은 기준을 적용한다.

### 자격 증명과 환경값

| 범위 | 저장소에 올리기 전 기본 처리 |
| --- | --- |
| **AWS** | AWS Access Key ID, Secret Access Key, STS 세션 토큰, AWS 자격 증명 파일은 커밋·출력 금지. EC2의 Jenkins는 필요한 권한만 부여한 IAM 역할을 사용하고 GitHub Actions에서 AWS에 접근할 때는 저장소와 브랜치 또는 환경으로 신뢰 범위를 제한한 OIDC 역할을 사용한다. 장기 키가 불가피하면 담당자가 승인된 비밀 저장소에서 관리한다. [AWS 액세스 키 지침](https://docs.aws.amazon.com/IAM/latest/UserGuide/securing-access-keys.html) |
| **CI/CD·컨테이너** | SSH 개인키·PEM, GitHub PAT, Jenkins API 토큰, 웹훅 공유 비밀, 레지스트리 토큰, kubeconfig와 Kubernetes Secret 원본을 제외한다. Jenkins Credentials·GitHub Actions Secrets·승인된 비밀 저장소에서 실행 시 주입하고 Jenkinsfile·워크플로에는 자격 증명 ID와 변수명만 적는다. Docker 이미지, 빌드 인자, 로그에 비밀값을 남기지 않는다. |
| **서버·DB·메일** | Linux·Tomcat·MariaDB·RDS·Redis·SMTP 및 메일 계정의 인증 정보와 TLS 개인키는 비밀 저장소에서 관리한다. 실제 DB 덤프, 운영 메일 원문, 사용자 파일은 공개하지 않는다. 재현에는 샘플 데이터와 마스킹한 결과를 사용한다. |
| **네트워크·보안** | IPsec PSK, 장비 로그인·enable 비밀번호, SNMP 커뮤니티 문자열, 원본 장비 설정·패킷 캡처·보안 로그의 민감값을 제외한다. 공개 구성도와 증빙은 예시 주소를 쓰고 VLAN·ACL·라우팅은 필요한 설명과 검증 결과만 남긴다. |
| **환경별 설정** | 관리용 IP·호스트명·포트, DB 엔드포인트, AWS 계정·리소스 식별자는 환경 설정으로 분리하고 공개 자료에는 승인된 서비스 주소 또는 예시값을 사용한다. 코드는 `DEPLOY_HOST`, `DEPLOY_PORT`, `DB_HOST` 등으로 값을 받는다. `.env.example`에는 가짜 값만 두고 실제 `.env`와 로컬 인증 파일은 버전 관리에서 제외한다. |

관리 접속은 승인된 관리망이나 Bastion 경로를 쓰고, 방화벽 ACL·AWS 보안 그룹·IAM은 필요한 출발지와 권한만 허용한다. Jenkins 관리 화면, SSH, DB 관리 포트의 인터넷 전체 허용은 금지한다.

### 작업일지·캡처·PPT 게시 전

1. **코드와 설정에서 먼저 치환한다.** 실제 비밀값이 포함된 입력을 받으면 코드·명령 예시·일지에 복사하지 않고 자격 증명 참조나 변수명으로 바꾼다. 환경 변수로 주입한 비밀값도 셸 추적과 디버그 출력에서 제외한다.
2. **증빙을 확인한다.** 터미널·Jenkins 콘솔·AWS 콘솔·주소창·QR 코드에 표시된 토큰, 관리 주소, 계정 정보, 개인정보를 확인한다. 원본과 별도로 잘라내거나 해당 영역을 불투명하게 가린 사본을 만들고, 내보낸 PNG·PDF·PPT를 다시 열어 확인한다. PPT의 원본 이미지, 발표자 노트, 숨은 슬라이드에도 민감값을 남기지 않는다.
3. **커밋·푸시 전에 확인한다.** 스테이징된 파일 목록과 diff를 확인하고 이미지·문서·압축파일은 실제 내용도 확인한다. 사용 가능한 비밀값 검사나 GitHub 푸시 보호 경고가 있으면 원인을 확인하고, 민감값이 남은 파일은 수정한 뒤 게시한다. 일지와 PR에는 검증 결과와 마스킹한 증빙만 링크한다.

### 자동 검사

모든 push·PR에서 **gitleaks**가 비밀값을 검사하고, PR에서는 워크플로·Dockerfile·Kubernetes 매니페스트 형식과 코드 속 IP 주소를 확인한다. 로컬에서는 `pip install pre-commit && pre-commit install` 후 커밋할 때마다 같은 검사가 돈다. 세부 절차는 [SECURITY.md](SECURITY.md).

### 민감값이 공개된 경우

팀과 해당 계정 담당자에게 즉시 알리고 노출된 키·토큰·비밀번호를 폐기·교체한다. SSH 키라면 서버의 기존 공개키 등록도 제거한다. AWS 키는 사용 중지 후 CloudTrail과 비용·리소스 변경을 확인하고, 필요하면 해당 자격 증명으로 발급된 세션도 차단한다. 이어서 공개 파일·PR·로그·아티팩트와 영향을 받은 Git 이력을 확인해 담당자와 정리한다. 노출 신고나 이슈에는 비밀값 원문을 붙이지 않는다. [AWS 자격 증명 노출 대응](https://aws.amazon.com/blogs/security/what-to-do-if-you-inadvertently-expose-an-aws-access-key/)

---

<div align="center">

**SMOKE — Infrastructure Transformation Project**

이준호 · 이우빈 · 강찬영

[전체 시연 영상](https://www.youtube.com/watch?v=oy39zR8fQdY)

</div>
