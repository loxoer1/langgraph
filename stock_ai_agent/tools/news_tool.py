"""뉴스 수집/요약 도구 모듈입니다."""

from __future__ import annotations

from datetime import datetime
from typing import Dict, List

import yfinance as yf


def fetch_recent_news(ticker: str, limit: int = 5) -> List[Dict[str, str]]:
    """yfinance 기반으로 최근 뉴스 제목/링크를 가져옵니다.

    네트워크/소스 상태에 따라 빈 결과가 반환될 수 있습니다.
    """

    try:
        ticker_obj = yf.Ticker(ticker)
        items = ticker_obj.news or []
    except Exception:
        items = []

    news_list: List[Dict[str, str]] = []
    for item in items[:limit]:
        title = item.get("title", "제목 없음")
        link = item.get("link", "")
        provider = item.get("publisher", "출처 미상")
        timestamp = item.get("providerPublishTime")
        published_at = ""
        if timestamp:
            try:
                published_at = datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d")
            except Exception:
                published_at = ""

        news_list.append(
            {
                "title": title,
                "link": link,
                "provider": provider,
                "published_at": published_at,
            }
        )

    return news_list


def build_news_fallback_message() -> str:
    """뉴스가 없을 때 표시할 대체 메시지."""

    return (
        "현재 자동 뉴스 수집 결과가 부족합니다. "
        "대체로 증권사 리포트, 기업 공시, 최근 실적 발표 자료를 함께 확인해 주세요."
    )
