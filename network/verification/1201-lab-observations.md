# 12/01 네트워크 실습 관찰 (팀 최종 환경 동일성 미확인)

당일 사용자 대화에서 회수한 실행 결과 요약이다. 실제 주소·관리 포트는 공개하지 않는다. 원본 콘솔 전체를 복원한 로그가 아니다.

| 항목 | 확인 범위 |
| --- | --- |
| pfSense 포트 전달 | 외부 시험 단말에서 변환된 TCP 포트를 통해 Ubuntu SSH 접속 성공 보고. 호스트 방화벽 허용 후 접속 확인. |
| SPAN | SW-1에서 Gi0/0 RX를 Gi0/2로 복제하도록 설정 출력 확인. 실제 tcpdump 캡처 결과는 미확보. |
| 1:1 NAT | pfSense VIP와 Ubuntu 간 매핑 설정 보고. 해당 매핑의 독립적인 통신 성공은 미확인. |
| 정적 경로 | R1 라우팅 테이블에 VIP 대역 /29 정적 경로가 설치된 출력 확인. |
| OSPF | route-map만 지정한 재분배 명령이 오류로 거부됨. 수정 명령 실행 성공은 미확인. |

공개용 설정 발췌 (SPAN):
```text
monitor session 1 source interface Gi0/0 rx
monitor session 1 destination interface Gi0/2
```

후속 검증 예시 (실행 결과 아님):
```text
router ospf <PROCESS_ID>
 redistribute static subnets route-map VIP-ONLY
```
수신 라우터의 경로와 실제 왕복 통신을 확인해야 한다. 본 기록은 팀 NET2/NET4 완료, 본사·지사 VPN 또는 절체 성공의 근거가 아니다.
