# stock_ai_agent

초보 투자자를 위한 **주식 투자 분석 보조 AI** 프로젝트입니다.

> 자동매매 봇이 아닙니다. 실제 주문 API를 사용하지 않습니다.

---

## 1) 프로젝트 개요

사용자가 종목 티커를 입력하면 다음을 수행합니다.

1. 최근 주가 데이터 조회 (3개월 또는 6개월)
2. 기술적 지표 계산 (MA20, MA60, RSI)
3. 최근 뉴스 수집 (가능한 범위)
4. OpenAI 기반 한국어 리포트 생성
5. 보수적 의견(관심/관망/주의) 및 리스크 안내

마지막에는 반드시 다음 경고문을 표시합니다.

`이 결과는 투자 권유가 아닌 참고용 정보입니다.`

---

## 2) 폴더 구조

```txt
stock_ai_agent/
  app.py
  agents/
    report_agent.py
  tools/
    market_data.py
    indicators.py
    news_tool.py
  utils/
    config.py
  requirements.txt
  .env.example
  README.md
```

---

## 3) 설치 방법

### 3-1. Python 버전

Python 3.10 이상 권장

### 3-2. 가상환경 생성 및 활성화

#### macOS / Linux

```bash
cd stock_ai_agent
python -m venv .venv
source .venv/bin/activate
```

#### Windows (PowerShell)

```powershell
cd stock_ai_agent
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3-3. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3-4. 환경변수 파일 생성

```bash
cp .env.example .env
```

`.env` 파일에서 `OPENAI_API_KEY` 값을 실제 키로 바꿔주세요.

---

## 4) 실행 방법

```bash
streamlit run app.py
```

브라우저가 열리면 아래 순서로 사용합니다.

1. 티커 입력 (예: `AAPL`, `MSFT`, `005930.KS`)
2. 조회 기간 선택 (`3mo` 또는 `6mo`)
3. `분석 시작` 버튼 클릭
4. 지표/뉴스/AI 리포트 확인

---

## 5) 테스트 방법

간단한 동작 확인용 체크 명령입니다.

```bash
python -m py_compile app.py agents/report_agent.py tools/market_data.py tools/indicators.py tools/news_tool.py utils/config.py
```

추가로, 실제 실행 테스트:

```bash
streamlit run app.py
```

앱에서 `AAPL` 같은 티커를 입력해 보고 오류 없이 리포트가 나오면 정상입니다.

---

## 6) 자주 나는 오류와 해결법

### 오류 1: `OPENAI_API_KEY가 설정되지 않았습니다`

- 원인: `.env`가 없거나 키가 비어 있음
- 해결:
  1. `cp .env.example .env`
  2. `.env`에 실제 키 입력
  3. 앱 재실행

### 오류 2: `주가 데이터가 비어 있습니다`

- 원인: 티커 형식이 잘못됨
- 해결:
  - 미국: `AAPL`, `MSFT`
  - 한국: `005930.KS` (접미사 필요)

### 오류 3: 뉴스가 비어 있음

- 원인: yfinance 뉴스 소스가 일시적으로 비거나 제한됨
- 해결:
  - 앱은 자동으로 대체 안내 문구를 보여줍니다.
  - 확장 버전에서 NewsAPI/Naver API 등을 추가 연동할 수 있습니다.

### 오류 4: OpenAI 호출 실패(네트워크/요금제/권한)

- 원인: 네트워크 문제, API 키 권한, 사용 한도
- 해결:
  - 인터넷 연결 확인
  - API 키 재발급/권한 확인
  - 모델명을 `gpt-4o-mini`로 유지

---

## 7) MVP와 확장 아이디어

### MVP (현재 구현)

- 단일 종목 입력
- yfinance 가격 조회
- MA20/MA60/RSI 계산
- 간단 추세 판별
- 뉴스 제목 수집
- OpenAI 리포트 생성

### 확장 버전

- 종목명 → 티커 자동 매핑 기능 강화
- 뉴스 전용 API 연동(NewsAPI 등)
- 재무지표(PER, PBR, 매출 성장률) 추가
- 종목 비교(2~3개 동시 분석)
- 리포트 PDF 저장 기능

---

## 8) 주의사항

- 이 프로젝트는 **교육/참고용 분석 도구**입니다.
- 자동매매, 주문 실행 기능은 포함하지 않습니다.
- 투자 판단과 책임은 본인에게 있습니다.

`이 결과는 투자 권유가 아닌 참고용 정보입니다.`
