# 2026-12-02 DAY5 — AWS 비용 알림·예산 수신 검증

담당: **이우빈 · AWS**. 비용 집계와 예산 초과를 Slack에서 확인하고, 지원 요금과 인프라 비용을 구분해 인계하기 위한 작업이다. 아래는 실제 첨부·화면의 기록이며, 이번 GitHub 정리 과정에서 알림을 보내거나 AWS 구성을 변경하지 않았다.

## 1. 확보한 원문과 버전 경계

사용자 첨부 `lambda_function.zip`은 **11:15:58 KST 업로드**, 안의 `lambda_function.py`는 **4,500 bytes**다. [원문 코드](cost-report/lambda_function.py)와 [코드 설명](cost-report/README.md)에 내용·순서를 그대로 보존했다. 코드에 비밀값이 없는지 확인하고 Python 구문 분석만 했다. ZIP 상단의 Python 3.12 설명을 실제 런타임 콘솔 확인으로 확대하지 않는다.

그 이후 수동 실행 화면에는 초기 ZIP에 없는 `support`, `ce_pages` 필드가 있고, Slack 메시지는 지원 요금 제외 일평균과 예상 소진일을 계산한다. 초기 ZIP을 그 성공 실행의 정확한 배포본으로 표시하지 않는다.

예약 게시 PR #68의 출처를 확인한 뒤 **11:58:48 KST에 제공된 `smoke-cost-report-v3.zip`을 추가 회수**했다. ZIP 안의 [v3 Python 전문](cost-report/latest-available-v3/lambda_function.py) 7,130bytes를 별도 보존했다. 파일 메타데이터상 `model_generated=true`인 이전 대화의 제공 코드다. [정적 비교와 바이트 보존](cost-report/latest-available-v3/README.md) 결과 Support 분리·페이지 처리·로그 및 반환 필드·Slack 계산이 후속 화면과 일치한다. 따라서 최신 확보 소스 전문의 부재는 해소됐지만, **AWS에서 실제 배포 코드를 직접 읽거나 패키지 해시를 대조하지 않아 배포 바이트의 동일성은 미확인**이다. 코드에 맞추어 실행 로그를 만들거나 화면에 맞추어 원문을 수정하지 않았다.

## 2. 구성과 선택 이유

| 구성 | 실제 자료에서 확인한 역할 | 확인 범위 |
| --- | --- | --- |
| Cost Explorer | 비용의 서비스별·월별 집계 | ZIP 원문은 `GetCostAndUsage`, `UnblendedCost`, Credit/Refund 제외 필터 사용 |
| SSM Parameter Store | Slack webhook을 코드 밖에 보관 | ZIP은 `WEBHOOK_PARAM`을 `WithDecryption=True`로 읽음. 실제 비밀값 미수집·미게시 |
| Lambda | 집계 결과 계산·Slack HTTP 전송 | 수동 테스트 Succeeded와 `slack_status=200` 확인 |
| EventBridge Scheduler | 4시간 반복 호출 설정 | 활성·`rate(4 hours)`·`Asia/Seoul` 확인. 자동 트리거 성공은 별도 미확인 |
| AWS Budgets·SNS | 비용 임계 알림 전달 | ACTUAL80%, FORECASTED100%, ACTUAL100%의 SNS 구독 조회 확인 |
| Slack | 비용 보고와 Budgets 알림 수신 | 비용12:06 KST, Budgets12:14 KST 실제 메시지 화면 확인 |

이 구성은 비밀값을 코드에 넣지 않고 주기 집계와 임계 알림을 별도로 확인하는 데 사용됐다. 실제 IAM 정책 전문·환경 변수 전체·Scheduler IaC가 확보되지 않아 완성 배포 코드를 임의로 생성하지 않는다.

## 3. 당일 순서와 검증 결과

표의 업로드 시각은 실행 시각과 다르다. 화면에 실행·메시지 시각이 있으면 별도로 표시했다.

| 순서 | 실제 원본·업로드 KST | 결과와 증명 범위 |
| --- | --- | --- |
| 1 | ZIP 11:15:58 | 초기 함수 소스 확보. 배포 또는 실행 성공 증빙이 아님 |
| 2 | v3 ZIP 11:58:48, 후속 추가 회수 | 이전 대화에서 제공된 7,130byte 코드 원문. 후속 화면과 구조 부합, 배포 패키지 동일성은 미확인 |
| 3 | [수동 실행](../evidence/1202-lambda-cost-manual-success-masked.png), 11:59:25 | `Status: Succeeded`, `ok=true`, `slack_status=200`, `ce_pages=1`; 로그 `total=80.24`, `support=29.97` |
| 4 | [반복 설정](../evidence/1202-cost-scheduler-enabled-masked.png), 12:08:26 | 화면 생성 시각12:06:01 KST, 활성·4시간·Asia/Seoul. 예약 자동 실행 성공은 미확인 |
| 5 | [SNS 구독](../evidence/1202-budgets-sns-three-notifications-masked.png), 12:16:01 | 세 종류 임계 알림에 SNS 구독 존재. 세 종류 모두 실제 발생했다는 뜻은 아님 |
| 6 | [Budgets 수신](../evidence/1202-budgets-slack-alert-received-masked.png), 12:17:30 | 화면 메시지12:14 KST, 예산20USD·임계16USD·실제33.52USD |
| 7 | [수정된 비용 메시지](../evidence/1202-cost-report-slack-corrected-masked.png), 12:17:46 | 화면 메시지12:06 KST. 누적 비용·지원 요금·추정 잔여액을 구분 |

수동 실행 화면의 Duration은 **1,729.08ms**, Billed Duration **2,224ms**, 설정 메모리 **128MB**, Max Memory Used **94MB**, Init Duration **494.86ms**다. 이 한 번의 기록을 평균 성능이나 월 비용 실측으로 사용하지 않는다. Request ID와 계정 식별자는 공개 사본에서 제거했다.

## 4. 12:06 KST 비용 메시지의 실제 숫자

| 항목 | 화면 값 | 해석 |
| --- | ---: | --- |
| 집계 기간 | 2026-11-25~2026-12-02 UTC | 메시지에 적힌 집계 기준 |
| 이번 달 비용 | **$33.52** | 메시지의 이번 달 UTC 집계 |
| 크레딧 차감 전 누적 | **$80.24** | Cost Explorer 기반 계정 전체 추정치 |
| AWS Support 요금 | **$29.97** | 누적 지원 요금 표시 |
| 지원 요금 제외 비용 | **$50.27** | 80.24−29.97 |
| 지원 요금 제외 일평균 | **$6.28** | 실제 메시지 값. 추가 확보 v3의 50.27÷8일 계산과 부합 |
| 전체 지급 크레딧 설정값 | **$160.00** | 사용자가 설정한 입력액 |
| 추정 잔여 크레딧 | **$79.76** | 160−80.24. AWS 실제 크레딧 잔액 조회 결과가 아님 |
| 소진 예상 | **2026-12-15경, 약12.7일 후** | 지원 요금이 더 없고 평균 사용량이 유지된다는 메시지의 가정 |

이번 달 주요 항목은 메시지에 AWS Business Support+ $29.00, EC2 $1.53, EKS $1.10, EC2 기타 $0.79로 표시됐다. 누적 Support29.97과 이번 달 Support29.00은 기간이 다르므로 같은 값으로 대체하지 않는다. 서비스 단가·최종 청구·환불·지원 플랜 변경을 이번 자료만으로 확정하지 않는다.

예산20USD와 현재33.52USD의 초과 알림을 실제 수신했지만, 예산을 재설정하거나 사용량을 줄였다는 증빙은 아니다. 크레딧 적용 대상·만료일·Support 처리·집계 지연은 별도 확인 사항이다. 코드 주석의 API 단가 설명도 원문 보존이며 현재 요금 검증 자료가 아니다.

## 5. 남은 작업·인계

1. 추가 확보한 v3를 실제 배포 패키지·환경 설정과 대조한다. 제공 코드와 화면의 부합을 배포 바이트 동일성으로 바꾸지 않는다. webhook·SSM 값·토큰은 게시하지 않는다.
2. Scheduler가 실제로 호출한 실행 로그와 Slack 수신을 확인한다. 현재 확보한 수동 테스트를 정기 실행 성공으로 표시하지 않는다.
3. Support 요금·크레딧 적용·예산 기준을 담당자와 확인한다. 환불 성공이나 정확한 소진일을 보장하지 않는다.
4. SNS 세 임계값의 구독은 확인했지만 모든 이벤트의 발생·전달을 개별 검증한 것은 아니다.

실제 비용 Slack 메시지와 Budgets 알림 화면은 위 링크로 보존했다. 이미 확인된 이 두 수신 증빙을 다시 요청하지 않는다.
