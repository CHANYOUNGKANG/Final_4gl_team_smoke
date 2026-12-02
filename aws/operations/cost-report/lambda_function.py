"""
smoke-cost-report — 4시간마다 AWS 사용 금액을 슬랙으로 보내는 Lambda (Python 3.12)

흐름: EventBridge Scheduler(4시간) → 이 Lambda → Cost Explorer 조회 → 슬랙 웹훅
환경 변수 (실제 값은 콘솔에만, 저장소·캡처에 남기지 않기)
  WEBHOOK_PARAM   SSM 파라미터 이름 (SecureString, 값 = 슬랙 웹훅 주소)  예: /smoke/slack/cost-webhook
  PROJECT_START   프로젝트 비용 집계 시작일 (YYYY-MM-DD)                 예: 2026-11-24
  CREDIT_TOTAL    받은 크레딧 합계 (달러)                                 예: 140
IAM 권한: ce:GetCostAndUsage, ssm:GetParameter(이 파라미터만), CloudWatch Logs 기본
비용 참고: Cost Explorer API 는 호출 1번에 0.01달러. 이 함수는 실행마다 1번만 호출 (하루 6번 ≈ 월 1.8달러)
"""
import datetime
import json
import os
import urllib.request

import boto3

ce = boto3.client("ce", region_name="us-east-1")   # Cost Explorer 는 us-east-1 엔드포인트
ssm = boto3.client("ssm")
KST = datetime.timezone(datetime.timedelta(hours=9))

# 크레딧·환불을 빼고 "실제로 쓴 금액"만 본다 (크레딧을 넣으면 청구액 0달러로만 보임)
NO_CREDIT = {"Not": {"Dimensions": {"Key": "RECORD_TYPE", "Values": ["Credit", "Refund"]}}}

SHORT = {
    "Amazon Elastic Container Service for Kubernetes": "EKS",
    "Amazon Elastic Compute Cloud - Compute": "EC2",
    "EC2 - Other": "EC2 기타(EBS·NAT 등)",
    "Amazon Relational Database Service": "RDS",
    "Amazon ElastiCache": "ElastiCache",
    "Amazon Elastic Load Balancing": "ALB",
    "Amazon Virtual Private Cloud": "VPC(NAT·IP)",
    "Amazon Simple Storage Service": "S3",
    "Amazon CloudFront": "CloudFront",
    "Amazon Elastic File System": "EFS",
    "Amazon Route 53": "Route 53",
    "AmazonCloudWatch": "CloudWatch",
}


def webhook_url():
    return ssm.get_parameter(Name=os.environ["WEBHOOK_PARAM"], WithDecryption=True)["Parameter"]["Value"]


def post_slack(text):
    req = urllib.request.Request(
        webhook_url(),
        data=json.dumps({"text": text}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as r:
        return r.status


def lambda_handler(event, context):
    now = datetime.datetime.now(KST)
    start = os.environ.get("PROJECT_START", now.date().replace(day=1).isoformat())
    end = (now.date() + datetime.timedelta(days=1)).isoformat()      # 오늘까지 포함
    credit = float(os.environ.get("CREDIT_TOTAL", "0") or 0)

    # 한 번의 호출로 월별 × 서비스별 금액을 받는다
    res = ce.get_cost_and_usage(
        TimePeriod={"Start": start, "End": end},
        Granularity="MONTHLY",
        Metrics=["UnblendedCost"],
        Filter=NO_CREDIT,
        GroupBy=[{"Type": "DIMENSION", "Key": "SERVICE"}],
    )

    total = 0.0
    month_total = 0.0
    month_by_svc = {}
    this_month = now.strftime("%Y-%m")
    for period in res["ResultsByTime"]:
        is_this_month = period["TimePeriod"]["Start"].startswith(this_month)
        for g in period["Groups"]:
            amt = float(g["Metrics"]["UnblendedCost"]["Amount"])
            total += amt
            if is_this_month:
                month_total += amt
                name = SHORT.get(g["Keys"][0], g["Keys"][0])
                month_by_svc[name] = month_by_svc.get(name, 0.0) + amt

    days = max((now.date() - datetime.date.fromisoformat(start)).days + 1, 1)
    per_day = total / days
    top = sorted(month_by_svc.items(), key=lambda x: -x[1])[:4]

    lines = [
        f"[비용] {now:%m/%d %H:%M} 기준 (크레딧 차감 전 사용액)",
        f"· 이번 달 {now:%m}월: ${month_total:,.2f}",
        f"· 프로젝트 누적: ${total:,.2f} (하루 평균 ${per_day:,.2f})",
    ]
    if credit:
        left = credit - total
        lines.append(f"· 크레딧 ${credit:,.0f} 중 남은 금액 약 ${left:,.2f}"
                     + (f" → 지금 속도면 약 {left / per_day:.0f}일 뒤 소진" if per_day > 0 and left > 0 else ""))
    if top:
        lines.append("· 이번 달 많이 쓴 곳: " + " · ".join(f"{n} ${a:,.2f}" for n, a in top))
    lines.append("(Cost Explorer 는 몇 시간 늦게 반영될 수 있어요)")

    text = "\n".join(lines)
    status = post_slack(text)
    print(json.dumps({"slack_status": status, "total": round(total, 2), "month": round(month_total, 2)}))
    return {"ok": status == 200}
