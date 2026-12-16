"""키움증권 REST API 연동 기본 템플릿."""
import os
import requests

KIWOOM_MOCK_URL = "https://mockapi.kiwoom.com"


def get_token(app_key: str, app_secret: str) -> str:
    url = f"{KIWOOM_MOCK_URL}/oauth2/token"
    body = {
        "grant_type": "client_credentials",
        "appkey": app_key,
        "secretkey": app_secret,
    }
    resp = requests.post(url, json=body, timeout=10)
    resp.raise_for_status()
    return resp.json()["token"]


def main() -> None:
    app_key = os.getenv("KIWOOM_APP_KEY", "").strip()
    app_secret = os.getenv("KIWOOM_APP_SECRET", "").strip()
    if not (app_key and app_secret):
        print("[키움] Secrets(KIWOOM_APP_KEY, KIWOOM_APP_SECRET) 미설정으로 건너뜁니다.")
        return
    token = get_token(app_key, app_secret)
    print(f"[키움 모의투자] 토큰 발급 성공 (길이 {len(token)})")


if __name__ == "__main__":
    main()
