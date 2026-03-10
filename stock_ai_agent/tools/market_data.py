"""주가 데이터를 조회하는 도구 모듈입니다."""

from __future__ import annotations

from typing import Tuple

import pandas as pd
import yfinance as yf


def resolve_ticker(user_input: str) -> Tuple[str, str]:
    """사용자 입력(종목명/티커)에서 티커와 표시명을 추론합니다.

    참고: yfinance는 정확한 종목명 검색을 직접 지원하지 않으므로,
    MVP에서는 티커 입력을 우선 권장합니다.

    Args:
        user_input: 사용자가 입력한 텍스트

    Returns:
        tuple[str, str]: (티커, 표시용 이름)
    """

    ticker = user_input.strip().upper()
    display_name = ticker
    return ticker, display_name


def fetch_price_data(ticker: str, period: str = "6mo", interval: str = "1d") -> pd.DataFrame:
    """최근 주가 데이터를 가져옵니다.

    Args:
        ticker: 종목 티커(예: AAPL, MSFT, 005930.KS)
        period: 조회 기간(기본 6개월)
        interval: 캔들 간격(기본 1일)

    Returns:
        pd.DataFrame: OHLCV 데이터

    Raises:
        ValueError: 데이터가 없거나 다운로드에 실패했을 때
    """

    try:
        df = yf.download(ticker, period=period, interval=interval, progress=False, auto_adjust=False)
    except Exception as exc:
        raise ValueError(f"주가 데이터 조회 중 오류가 발생했습니다: {exc}") from exc

    if df.empty:
        raise ValueError(
            "주가 데이터가 비어 있습니다. 티커가 올바른지 확인하세요. "
            "한국 주식은 예: 005930.KS 형식이 필요합니다."
        )

    # 멀티 인덱스 컬럼이 올 수 있어 단일 컬럼으로 정리
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [col[0] for col in df.columns]

    required_cols = {"Open", "High", "Low", "Close"}
    if not required_cols.issubset(set(df.columns)):
        raise ValueError("예상한 가격 컬럼(Open/High/Low/Close)을 찾지 못했습니다.")

    return df
