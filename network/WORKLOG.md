# 네트워크·보안 작업일지

## 2026-12-01 · DAY 4 — 범위 변경 인계 및 별도 실습 기록

### 실제 확인한 결과
- 최신 main README 및 [#1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1): 팀 22/32, 네트워크 1/8. 기존 NET1 근거 유지.
- [#45](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/45)에 Slack 통합 및 네트워크 제외·3인 체제 보고가 있으나 공통 요구사항 변경 합의는 확인되지 않았다. 기존 범위와 점수를 임의 변경하지 않는다.
- 당일 사용자 실습 대화에서 pfSense 포트 전달을 통한 Ubuntu SSH 접속 성공 보고, 스위치 수신 SPAN 설정, VIP 1:1 NAT 설정 및 정적 경로 조회를 확인했다. 해당 실습망이 팀 최종 GNS3 환경과 동일하다는 근거는 부족하다. [실습 요약](verification/1201-lab-observations.md) 참조. 공식 이정표 실행 점수로 등록하지 않는다.

### 막힌 부분
- 정적 경로의 OSPF 재분배 시도에서 원본 프로토콜 누락 오류 발생. 수정 후 성공 출력은 미확보.
- 기존 VLAN20 중복, CPU hog, Core2/HSRP901, 최종 DB 경로 및 VPN/ACL/IDS/절체 해결 증빙은 미확보.
- #45 범위 합의 전 기존 #11 및 #29를 종료하지 않는다.

### 다음 작업
- 팀과 네트워크 범위 및 담당 인계 확정. 범위 유지 시 기존 WBS 12/03 목표와 실제 검증 가능 범위 재대조.
- 별도 실습에서 OSPF 재분배 및 수신 라우터 경로 확인, SPAN 캡처 실제 결과 확보. 최종 팀 환경과 동일성 확인 전 실적 합산 금지.

### 증빙
- 당일 대화에서 회수한 사용자 실행 기록 요약. 원본 장비 설정·PCAP·검증된 마스킹 이미지 미첨부.

## 2026-11-30 · DAY 3 — 통합 검증 인계 점검

### 실제 확인한 결과
- 저장소의 [DAY3 기록](../docs/daily/1130.md)과 [인계표](../docs/delivery/README.md)를 대조했다. CI/CD 담당 기록에는 실제 JSP 자동 배포 연쇄 HTTP 148/148 및 합성 실패 롤백 HTTP 262/262 성공이 있다. 이는 네트워크 담당 장비 실측이나 본사·지사 절체 결과가 아니다.
- [공식 진행률 #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1): 전체 21/32, 네트워크 1/8. DAY3 네트워크 신규 실행 근거는 확인되지 않았다.
- [운영 알림 #29](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/29)는 VPN 미연결 환경에서 관리 서버가 HTTPS로 SQS를 조회하는 인계안을 추적한다. 실제 수신 성공으로 판정하지 않는다.

### 막힌 부분
- VLAN20 중복 주소, CPU hog 원인, Core2/HSRP901, 최종 GNS3 서비스·DB 경로 및 [주소 인계 #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)은 해결 증빙 미확보.
- ACL/NAT/VPN/IDS 및 네트워크 절체 시간은 미검증. 다른 파트의 ALB 전환 시간을 네트워크 절체 시간으로 사용하지 않는다.

### 다음 작업
- 네트워크: 중복 주소와 L2 경로 조사, Core2/HSRP901 및 절체 실측.
- 네트워크·서버: 서비스/DB 주소·게이트웨이 합의, 최종 경로 TCP 3306/2049 허용·차단 검증.
- 네트워크·서버·AWS: #29의 HTTPS 송신 경로 및 최소 허용 정책 협의, 동일 시험 식별자·발생 시각과 IDS/운영 메일 수신 로그 대조. 실제 접속값은 비공개 인계.

### 증빙
- 위 DAY3 공통 기록 및 이슈 #1/#11/#29. 신규 장비 Config·콘솔 원본·증빙 이미지는 확보하지 못했다.

## 2026-11-27 · DAY 2 — 저장소 인계 점검

### 실제 확인한 결과
- DAY1 네트워크 PR [#14](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/pull/14)가 main에 병합되어 설정 예시와 검증 기록이 보존되어 있다.
- [진행률 이슈 #1](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/1) 기준 NET1 구현 근거 1점, 네트워크 1/8점이다. 실행 근거 등록과 실제 통합 시험은 별개다.
- [인계 이슈 #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11)에 네트워크·서버 P0 조치 순서가 추가되어 있다. 이는 조치 계획이지 실행 결과가 아니다.
- 오늘 새 장비 실행 로그나 네트워크 설정 변경은 확인하지 못했다.

### 막힌 부분
- VLAN 20 주소 중복과 IOSv CPU hog 원인은 해결 확인 전이다.
- Core2 및 VLAN 901 HSRP 최종 상태, 절체, 최종 GNS3 경로의 서비스·DB 통신은 미검증이다.
- 실제 VM 주소와 공통 IP 계획 불일치는 서버 담당 합의 전이다.

### 다음 작업
- 네트워크 담당: VMnet2, 복제 VM NIC, Core SVI 주소/MAC, Cloud 이중 연결을 대조하고 중복 원인을 확인한다.
- 네트워크·서버 담당: Core 인터페이스/HSRP/trunk/MAC 표와 서버 주소/라우팅/게이트웨이 응답을 대조한다.
- 최종 경로에서 웹→DB TCP 3306 및 NFS TCP 2049를 검증하고 DB 계정 host 범위를 합의한다. 실제 환경값은 공개하지 않는다.
- 이후 ACL 허용·차단, VPN, 절체 시간, IDS·메일 연동을 실측한다.

### 증빙
- PR #14, 이슈 #1 및 #11. 기존 [DAY1 검증](verification/1126-day1.md)과 [마스킹 캡처](evidence/1126-pfsense-wan-ping-masked.png)를 재사용한다.
- 당일 신규 캡처·원본 콘솔 로그는 미확보이며 추가하지 않았다.

## 2026-11-26 · DAY 1 — GNS3 본사 코어 및 지사 기초 연결

### 실제 확인한 결과
- Core1에서 rapid-PVST, L3 routing, VLAN 10/20/30/40/901 SVI 및 HSRPv2 설정을 적용하고 저장했다.
- VLAN 10~40과 901 SVI up/up 확인. 업무 VLAN 10~40 HSRP Active 확인. VLAN 901 최종 상태는 재확인 필요.
- Core1에서 관리 서버 방향 ICMP 5/5 성공(당일 콘솔 기록 요약).
- pfSense에서 문서용 WAN 인접 라우터로 ICMP 응답 2건 확인. 인터넷 전체 또는 VPN 성공을 의미하지 않는다.
- 설계 화면과 현재 실습 주소 체계 간 차이가 있어 공통 주소표 확정은 보류한다.

### 막힌 부분
- VLAN 20 SVI 주소 중복 로그 반복. VMware VMnet2 호스트 어댑터가 동일 주소를 사용한 화면 확인. 로컬 분리 이후에도 로그가 관찰되어 상대 VMnet 및 중복 L2 경로를 확인해야 한다. 해결 판정 보류.
- IOSv Net Input CPU hog 로그 관찰. 원인은 확정하지 않았다.
- 공통 IP 계획과 실제 실습 대역 불일치: [인계 이슈 #11](https://github.com/CHANYOUNGKANG/Final_4gl_team_smoke/issues/11). DB 연결 및 VPN/ACL 검증 완료로 표시하지 않는다.

### 다음 작업
- 네트워크 담당: 중복 주소/MAC 경로 확인, HSRP 901 및 Core2 상태 재검증, 절체 시험.
- 서버 담당과 서비스·DB VM 주소/게이트웨이/라우팅 및 MariaDB host 범위 대조 후 공통 IP 계획 확정.
- 본사/지사 통신, 방화벽 허용·차단, VPN, IDS 연동을 순차 검증.

### 증빙
- [DAY1 검증 기록](verification/1126-day1.md)
- [토폴로지 및 주소 대조](topology/1126-day1.md)
- [Core1 설정 요약 및 예시](topology/1126-core1-config.md)
- [pfSense ICMP 응답 캡처](evidence/1126-pfsense-wan-ping-masked.png)

원본 장비 설정, 실제 관리 주소 및 식별자는 공개하지 않는다. 콘솔 기록 요약은 원본 로그 첨부와 구분한다.
