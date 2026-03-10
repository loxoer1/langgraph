"""기술적 지표 계산 모듈입니다."""

from __future__ import annotations

from typing import Dict

import pandas as pd


def calculate_rsi(close: pd.Series, window: int = 14) -> pd.Series:
    """RSI(상대강도지수)를 계산합니다.

    Args:
        close: 종가 시리즈
        window: RSI 기간(기본 14)

    Returns:
        pd.Series: RSI 값
    """

    delta = close.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window=window, min_periods=window).mean()
    avg_loss = loss.rolling(window=window, min_periods=window).mean()

    rs = avg_gain / avg_loss.replace(0, pd.NA)
    rsi = 100 - (100 / (1 + rs))
    return rsi.fillna(50)


def add_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """주가 데이터에 이동평균선/RSI 컬럼을 추가합니다."""

    out = df.copy()
    out["MA20"] = out["Close"].rolling(window=20).mean()
    out["MA60"] = out["Close"].rolling(window=60).mean()
    out["RSI14"] = calculate_rsi(out["Close"], window=14)
    return out


def detect_trend(df: pd.DataFrame) -> str:
    """최근 기술적 흐름을 상승/횡보/하락으로 단순 판별합니다."""

    recent = df.dropna(subset=["MA20", "MA60"])
    if recent.empty:
        return "횡보"

    last = recent.iloc[-1]
    close = float(last["Close"])
    ma20 = float(last["MA20"])
    ma60 = float(last["MA60"])

    # 매우 단순한 규칙 기반 판단 (MVP)
    if close > ma20 > ma60:
        return "상승"
    if close < ma20 < ma60:
        return "하락"
    return "횡보"


def summarize_indicator_values(df: pd.DataFrame) -> Dict[str, float]:
    """리포트 생성을 위해 최신 지표값을 딕셔너리로 반환합니다."""

    row = df.iloc[-1]
    return {
        "close": round(float(row["Close"]), 2),
        "ma20": round(float(row["MA20"]), 2) if pd.notna(row["MA20"]) else float("nan"),
        "ma60": round(float(row["MA60"]), 2) if pd.notna(row["MA60"]) else float("nan"),
        "rsi14": round(float(row["RSI14"]), 2),
    }
