# 📈 한국 주식 자동매매 & 장중 알림 봇

PC 없이 **GitHub Actions + 텔레그램**만으로 돌아가는 주식 감시·자동매매 스타터 저장소입니다.  
처음부터 실전 계좌로 돌리지 않고 **① 시세 알림 → ② 모의투자 검증 → ③ 소액 실전** 순서로 안전하게 시작할 수 있게 구성되어 있습니다.

## 포함된 기능
1. **텔레그램 장중 시세·목표가 알림 (`src/price_alert.py`)**
   - 증권사 API 키가 없어도 바로 실행 가능
   - 보유 종목(이노스페이스, 두산에너빌리티, 한국전력, 삼성전자) 시세 및 설정한 목표가/손절가 도달 시 텔레그램 알림
2. **한국투자증권(KIS) 모의투자 연동 (`src/kis_trader.py`)**
   - 모의투자 서버(`openapivts.koreainvestment.com:29443`) 기본 설정
   - 토큰 발급, 잔고 조회, 안전장치(`DRY_RUN=true` 기본값) 포함
3. **키움증권 REST API 연동 템플릿 (`src/kiwoom_trader.py`)**
   - 키움 REST API 앱키 연동용 기본 뼈대
4. **GitHub Actions 자동 실행 (`.github/workflows/stock-monitor.yml`)**
   - 평일 장중(09:00~15:30 KST) 15분 간격 자동 실행 및 수동 실행 지원

---

## 시작하는 순서 (폰에서 5분 세팅)

### 1단계 · 텔레그램 봇 만들기
1. 텔레그램에서 `@BotFather` 검색 후 `/newbot` 입력 → 봇 이름 정하고 **Bot Token** 복사
2. 만든 봇에게 아무 메시지나 1번 보낸 뒤, 브라우저에서  
   `https://api.telegram.org/bot<내_토큰>/getUpdates` 열어서 `"chat":{"id": 숫자}` (**Chat ID**) 확인

### 2단계 · GitHub Secrets 등록
이 저장소의 **Settings → Secrets and variables → Actions → New repository secret**에서 아래 값을 추가하세요.

| 이름 | 설명 | 필수 여부 |
| --- | --- | --- |
| `TELEGRAM_BOT_TOKEN` | 텔레그램 봇 토큰 | 알림 시 필수 |
| `TELEGRAM_CHAT_ID` | 내 텔레그램 Chat ID | 알림 시 필수 |
| `KIS_APP_KEY` | 한국투자증권 모의투자 App Key | KIS 연동 시 |
| `KIS_APP_SECRET` | 한국투자증권 모의투자 App Secret | KIS 연동 시 |
| `KIS_ACCOUNT_NO` | 계좌번호 앞 8자리 + 뒤 2자리 (예: `50123456-01`) | KIS 연동 시 |
| `KIWOOM_APP_KEY` | 키움증권 REST API App Key | 키움 연동 시 |
| `KIWOOM_APP_SECRET` | 키움증권 REST API App Secret | 키움 연동 시 |

### 3단계 · 수동 실행 테스트
저장소 상단 **Actions → Stock Monitor → Run workflow**를 눌러 텔레그램 알림이 정상 도착하는지 먼저 확인하세요.

> ⚠️ **안전 수칙**: `DRY_RUN=true` 상태에서는 실제 주문이 나가지 않습니다. 최소 2~4주 이상 모의투자와 알림 로그를 충분히 확인한 뒤에만 실전 계좌 전환을 검토하세요.
