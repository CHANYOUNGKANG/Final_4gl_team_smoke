"""SMOKE 비용 알림 (Python 3.12).
환경 변수: WEBHOOK_PARAM, PROJECT_START, CREDIT_TOTAL.
Cost Explorer 월별/서비스별 조회, SSM SecureString, Slack Incoming Webhook.
잔여액은 추정값이며 지원 요금은 포함한다. 지원 요금 제외 소진일은 가정치다.
API 페이지마다 비용 발생. 실제 웹훅 값은 코드와 로그에 포함하지 않는다.
"""
import datetime
import json
import os
from decimal import Decimal, ROUND_CEILING
import urllib.request

import boto3

ce = boto3.client("ce", region_name="us-east-1")   # Cost Explorer 는 us-east-1 엔드포인트
ssm = boto3.client("ssm")
KST = datetime.timezone(datetime.timedelta(hours=9))

# 크레딧 차감 전 비용: Credit, Refund 제외 (실제 크레딧 차감액과는 다를 수 있음)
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


def is_support(service):
    name = service.strip().casefold()
    return name.startswith(("aws support", "aws business support", "business support",
                            "developer support", "enterprise support", "enterprise on-ramp"))


def webhook_url():
    return ssm.get_parameter(Name=os.environ["WEBHOOK_PARAM"], WithDecryption=True)["Parameter"]["Value"]


def post_slack(text):
    # URL이나 응답 본문에 포함될 수 있는 인증 정보를 로그에 남기지 않는다.
    url = webhook_url()
    try:
        req = urllib.request.Request(
            url,
            data=json.dumps({"text": text}, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=10) as response:
            status = response.status
            body = response.read(1024).strip()
        if status != 200 or body != b"ok":
            raise RuntimeError("Slack webhook did not return HTTP 200 and ok")
        return status
    except Exception as exc:
        # 원본 예외 메시지는 URL을 포함할 수 있으므로 유형만 제공한다.
        raise RuntimeError(f"Slack delivery failed: {type(exc).__name__}") from None


def collect_costs(start, end, this_month):
    params = dict(
        TimePeriod={"Start": start, "End": end},
        Granularity="MONTHLY",
        Metrics=["UnblendedCost"],
        Filter=NO_CREDIT,
        GroupBy=[{"Type": "DIMENSION", "Key": "SERVICE"}],
    )
    total = month_total = support_total = Decimal("0")
    month_by_svc = {}
    pages = 0
    seen = set()
    while True:
        res = ce.get_cost_and_usage(**params)
        pages += 1
        for period in res["ResultsByTime"]:
            current = period["TimePeriod"]["Start"].startswith(this_month)
            for group in period["Groups"]:
                service = group["Keys"][0]
                metric = group["Metrics"]["UnblendedCost"]
                if metric["Unit"] != "USD":
                    raise RuntimeError("Unexpected Cost Explorer currency")
                amount = Decimal(metric["Amount"])
                total += amount
                if is_support(service):
                    support_total += amount
                if current:
                    month_total += amount
                    name = SHORT.get(service, service)
                    month_by_svc[name] = month_by_svc.get(name, Decimal("0")) + amount
        token = res.get("NextPageToken")
        if not token:
            break
        if token in seen:
            raise RuntimeError("Repeated Cost Explorer pagination token")
        seen.add(token)
        params["NextPageToken"] = token
    return total, month_total, support_total, month_by_svc, pages


def lambda_handler(event, context):
    now = datetime.datetime.now(KST)
    # AWS 비용 날짜는 UTC 기준, 알림 시간만 KST로 표시한다.
    today = now.astimezone(datetime.timezone.utc).date()
    start = datetime.date.fromisoformat(os.environ["PROJECT_START"])
    credit = Decimal(os.environ["CREDIT_TOTAL"])
    if start > today or not credit.is_finite() or credit <= 0:
        raise ValueError("Invalid PROJECT_START or CREDIT_TOTAL")
    end = today + datetime.timedelta(days=1)  # CE 종료일은 제외
    total, month_total, support, month_by_svc, pages = collect_costs(
        start.isoformat(), end.isoformat(), today.strftime("%Y-%m"))
    operating = total - support
    days = (today - start).days + 1
    per_day = operating / days
    left = credit - total
    lines = [
        f"[비용] SMOKE AWS 비용 리포트 | {now:%Y-%m-%d %H:%M} KST",
        f"· 집계: {start:%Y-%m-%d} ~ {today:%Y-%m-%d} (UTC)",
        f"· 이번 달 비용(UTC): ${month_total:,.2f}",
        f"· 크레딧 차감 전 누적 비용: ${total:,.2f}",
        f"· AWS Support 요금: ${support:,.2f}",
        f"· 지원 요금 제외 비용: ${operating:,.2f}",
        f"· 지원 요금 제외 일평균: ${per_day:,.2f}",
        f"· 전체 지급 크레딧(설정값): ${credit:,.2f}",
        f"· 추정 잔여 크레딧: ${max(left, Decimal('0')):,.2f}",
    ]
    if left <= 0:
        lines.append(f"· 크레딧 소진 추정 (총액 초과 ${-left:,.2f})")
    elif per_day > 0:
        remaining_days = left / per_day
        # 매우 작은 사용액에 의한 비현실적 날짜/overflow 방지.
        if remaining_days <= 3650:
            depletion = now.date() + datetime.timedelta(days=int(remaining_days.to_integral_value(rounding=ROUND_CEILING)))
            lines.append(f"· 소진 예상: {depletion:%Y-%m-%d}경 (약 {remaining_days:,.1f}일 후)")
        else:
            lines.append("· 소진 예상: 10년 이상으로 날짜 산정 생략")
    else:
        lines.append("· 소진 예상: 양의 일평균 비용이 없어 산정 불가")
    top = sorted(month_by_svc.items(), key=lambda x: -x[1])[:4]
    if top:
        lines.append("· 이번 달 주요 비용: " + " · ".join(f"{n} ${a:,.2f}" for n, a in top))
    lines.extend([
        "※ 계정 전체 Cost Explorer 기반 추정치이며 실제 크레딧 잔액과 다를 수 있습니다.",
        "※ 소진 예상은 향후 지원 요금이 없고 평균 비용이 유지된다는 가정입니다. 환불·복구·추가 지급 및 데이터 지연은 별도 확인이 필요합니다.",
    ])
    status = post_slack("\n".join(lines))
    print(json.dumps({"slack_status": status, "total": float(round(total, 2)),
                      "support": float(round(support, 2)), "ce_pages": pages}))
    return {"ok": True, "slack_status": status, "ce_pages": pages}
