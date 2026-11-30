"""Send one Jenkins deployment result using the bound Secret Text credential."""
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def main():
    result = {"SUCCESS": "성공", "FAILURE": "실패"}[os.environ["DEPLOY_RESULT"]]
    message = (
        f"[배포] {result} | {os.environ['JOB_NAME']} #{os.environ['BUILD_NUMBER']}"
        f" | {os.environ['DEPLOY_ACTION']}"
    )
    request = Request(
        os.environ["SLACK_WEBHOOK"].strip(),
        data=json.dumps({"text": message}, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=10) as response:
            if response.status != 200 or response.read(128).strip() != b"ok":
                raise SystemExit("Slack 응답 확인 필요")
    except HTTPError as error:
        raise SystemExit(f"Slack 발송 실패 HTTP {error.code}") from None
    except (URLError, TimeoutError):
        raise SystemExit("Slack 연결 실패") from None
    print("Slack 발송 성공")


if __name__ == "__main__":
    main()
