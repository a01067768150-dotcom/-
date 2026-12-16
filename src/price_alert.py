"""증권사 API 키 없이도 바로 쓰는 텔레그램 장중 시세·목표가 알림 스크립트."""
import os
from datetime import datetime, timedelta, timezone
import requests

KST = timezone(timedelta(hours=9))

# 보유 종목 및 알림 기준 (원하는 목표가/손절가로 자유롭게 수정하세요)
WATCHLIST = [
    {"code": "015760", "name": "한국전력", "buy_below": 26000, "sell_above": 34800, "pct_alert": 5.0},
    {"code": "005930", "name": "삼성전자", "buy_below": None, "sell_above": None, "pct_alert": 5.0},
    {"code": "034020", "name": "두산에너빌리티", "buy_below": None, "sell_above": None, "pct_alert": 5.0},
    {"code": "462350", "name": "이노스페이스", "buy_below": None, "sell_above": None, "pct_alert": 5.0},
]


def fetch_naver_price(code: str) -> dict:
    url = f"https://m.stock.naver.com/api/stock/{code}/basic"
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    price = int(str(data["closePrice"]).replace(",", ""))
    ratio = float(str(data["fluctuationsRatio"]).replace(",", ""))
    return {
        "code": code,
        "name": data.get("stockName", code),
        "price": price,
        "ratio": ratio,
        "status": data.get("marketStatus", "CLOSE"),
    }


def send_telegram(text: str) -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        print("[텔레그램 미설정] 출력만 확인:\n" + text)
        return
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    resp = requests.post(url, json={"chat_id": chat_id, "text": text}, timeout=10)
    resp.raise_for_status()


def main() -> None:
    now = datetime.now(KST)
    force_report = os.getenv("FORCE_REPORT", "false").lower() == "true"

    lines = []
    alerts = []

    for item in WATCHLIST:
        info = fetch_naver_price(item["code"])
        sign = "+" if info["ratio"] >= 0 else ""
        lines.append(f"• {info['name']}: {info['price']:,}원 ({sign}{info['ratio']:.2f}%)")

        if item["buy_below"] and info["price"] <= item["buy_below"]:
            alerts.append(f"📉 {info['name']} 매수 감시가({item['buy_below']:,}원) 도달: 현재 {info['price']:,}원")
        if item["sell_above"] and info["price"] >= item["sell_above"]:
            alerts.append(f"📈 {info['name']} 목표가({item['sell_above']:,}원) 도달: 현재 {info['price']:,}원")
        if abs(info["ratio"]) >= item["pct_alert"]:
            alerts.append(f"⚡ {info['name']} 급등락({sign}{info['ratio']:.2f}%): 현재 {info['price']:,}원")

    if alerts:
        msg = f"🔔 주식 조건 알림 ({now.strftime('%m/%d %H:%M')})\n\n" + "\n".join(alerts)
        send_telegram(msg)
    elif force_report:
        msg = f"📊 보유 종목 시세 테스트 ({now.strftime('%m/%d %H:%M')})\n\n" + "\n".join(lines)
        send_telegram(msg)
    else:
        print("조건 도달 종목 없음:", " | ".join(lines))


if __name__ == "__main__":
    main()
