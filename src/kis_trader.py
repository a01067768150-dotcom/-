"""한국투자증권(KIS) 모의투자 Open API 연동 기본 모듈."""
import os
import requests

# 모의투자 도메인 (실전 도메인으로 바꾸기 전 반드시 충분히 검증하세요)
KIS_BASE_URL = "https://openapivts.koreainvestment.com:29443"


def get_access_token(app_key: str, app_secret: str) -> str:
    url = f"{KIS_BASE_URL}/oauth2/tokenP"
    body = {
        "grant_type": "client_credentials",
        "appkey": app_key,
        "appsecret": app_secret,
    }
    resp = requests.post(url, json=body, timeout=10)
    resp.raise_for_status()
    return resp.json()["access_token"]


def get_balance(token: str, app_key: str, app_secret: str, account_no: str) -> dict:
    cano, prdt_cd = account_no.split("-")
    url = f"{KIS_BASE_URL}/uapi/domestic-stock/v1/trading/inquire-balance"
    headers = {
        "authorization": f"Bearer {token}",
        "appkey": app_key,
        "appsecret": app_secret,
        "tr_id": "VTTC8434R",  # 모의투자 잔고조회 TR
    }
    params = {
        "CANO": cano,
        "ACNT_PRDT_CD": prdt_cd,
        "AFHR_FLPR_YN": "N",
        "OFL_YN": "",
        "INQR_DVSN": "02",
        "UNPR_DVSN": "01",
        "FUND_STTL_ICLD_YN": "N",
        "FNCG_AMT_AUTO_RDPT_YN": "N",
        "PRCS_DVSN": "01",
        "CTX_AREA_FK100": "",
        "CTX_AREA_NK100": "",
    }
    resp = requests.get(url, headers=headers, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()


def main() -> None:
    app_key = os.getenv("KIS_APP_KEY", "").strip()
    app_secret = os.getenv("KIS_APP_SECRET", "").strip()
    account_no = os.getenv("KIS_ACCOUNT_NO", "").strip()

    if not (app_key and app_secret and account_no):
        print("[KIS] Secrets(KIS_APP_KEY, KIS_APP_SECRET, KIS_ACCOUNT_NO) 미설정으로 건너뜁니다.")
        return

    token = get_access_token(app_key, app_secret)
    balance = get_balance(token, app_key, app_secret, account_no)
    holdings = balance.get("output1", [])
    print(f"[KIS 모의투자] 보유 종목 수: {len(holdings)}개")
    for h in holdings:
        print(f" - {h.get('prdt_name')} ({h.get('pdno')}): {h.get('hldg_qty')}주 / 수익률 {h.get('evlu_pfls_rt')}%")


if __name__ == "__main__":
    main()
