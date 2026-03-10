"""Streamlit 기반 주식 투자 분석 보조 AI 앱."""

from __future__ import annotations

from typing import List

import pandas as pd
import streamlit as st
from openai import OpenAI

from agents.report_agent import generate_investment_report
from tools.indicators import add_indicators, detect_trend, summarize_indicator_values
from tools.market_data import fetch_price_data, resolve_ticker
from tools.news_tool import build_news_fallback_message, fetch_recent_news
from utils.config import load_settings


st.set_page_config(page_title="주식 투자 분석 AI", page_icon="📈", layout="wide")

st.title("📈 주식 투자 분석 보조 AI")
st.caption("자동매매가 아닌 투자 분석 참고용 도구입니다.")

with st.expander("사용 전 안내", expanded=True):
    st.markdown(
        """
- 이 앱은 초보 투자자를 위한 **분석 보조** 목적입니다.
- 실시간 체결/주문 기능은 포함하지 않습니다.
- 결과는 데이터 지연 또는 누락의 영향을 받을 수 있습니다.
"""
    )

user_input = st.text_input("종목명 또는 티커를 입력하세요 (예: AAPL, MSFT, 005930.KS)", value="AAPL")
period = st.selectbox("조회 기간", ["3mo", "6mo"], index=1)
run_button = st.button("분석 시작")


def _show_news(news_items: List[dict]) -> None:
    """뉴스 목록을 화면에 표시합니다."""

    if not news_items:
        st.info(build_news_fallback_message())
        return

    for item in news_items:
        title = item.get("title", "제목 없음")
        link = item.get("link", "")
        provider = item.get("provider", "출처 미상")
        date = item.get("published_at", "")

        if link:
            st.markdown(f"- [{title}]({link}) ({provider}, {date})")
        else:
            st.markdown(f"- {title} ({provider}, {date})")


if run_button:
    try:
        with st.spinner("데이터를 수집하고 리포트를 생성하는 중입니다..."):
            ticker, display_name = resolve_ticker(user_input)
            price_df = fetch_price_data(ticker=ticker, period=period)
            enriched_df = add_indicators(price_df)
            trend = detect_trend(enriched_df)
            indicator_snapshot = summarize_indicator_values(enriched_df)
            news_items = fetch_recent_news(ticker=ticker, limit=5)

            settings = load_settings()
            client = OpenAI(api_key=settings.openai_api_key)
            report = generate_investment_report(
                client=client,
                model_name=settings.model_name,
                ticker=ticker,
                trend=trend,
                indicators=indicator_snapshot,
                news=news_items,
            )

        col1, col2 = st.columns([1, 1])

        with col1:
            st.subheader(f"종목: {display_name}")
            st.metric("현재가(최근 종가)", f"{indicator_snapshot['close']}")
            st.write(f"추세 판별: **{trend}**")
            st.write(f"MA20: {indicator_snapshot['ma20']}")
            st.write(f"MA60: {indicator_snapshot['ma60']}")
            st.write(f"RSI14: {indicator_snapshot['rsi14']}")

            chart_df = enriched_df[["Close", "MA20", "MA60"]].dropna().copy()
            chart_df.index = pd.to_datetime(chart_df.index)
            st.line_chart(chart_df)

        with col2:
            st.subheader("최근 뉴스")
            _show_news(news_items)

        st.subheader("AI 종합 리포트")
        st.write(report)

    except Exception as exc:
        st.error(f"오류가 발생했습니다: {exc}")
        st.info(
            "티커 형식, 인터넷 연결, OPENAI_API_KEY 설정을 확인해 주세요. "
            "예: 한국 주식은 005930.KS 형태가 필요합니다."
        )

st.markdown("---")
st.warning("이 결과는 투자 권유가 아닌 참고용 정보입니다.")
