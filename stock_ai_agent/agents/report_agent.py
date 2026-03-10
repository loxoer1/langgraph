"""OpenAI를 사용해 최종 투자 참고 리포트를 생성하는 모듈입니다."""

from __future__ import annotations

import json
from typing import Dict, List

from openai import OpenAI


def _news_to_text(news: List[Dict[str, str]]) -> str:
    if not news:
        return "뉴스 데이터 없음"
    lines = []
    for idx, item in enumerate(news, start=1):
        lines.append(
            f"{idx}. {item.get('title', '')} | {item.get('provider', '')} | {item.get('published_at', '')}"
        )
    return "\n".join(lines)


def generate_investment_report(
    client: OpenAI,
    model_name: str,
    ticker: str,
    trend: str,
    indicators: Dict[str, float],
    news: List[Dict[str, str]],
) -> str:
    """시장 데이터/지표/뉴스를 기반으로 보수적 투자 의견 리포트를 생성합니다."""

    prompt = f"""
너는 초보 투자자를 돕는 보수적인 주식 분석 보조 AI다.
절대 단정적인 매수/매도 표현을 쓰지 말고 '관심', '관망', '주의' 중 하나로 종합 의견을 제시해라.

[입력 데이터]
- 티커: {ticker}
- 추세: {trend}
- 지표(JSON): {json.dumps(indicators, ensure_ascii=False)}
- 뉴스 목록:
{_news_to_text(news)}

[출력 형식]
아래 항목을 한국어로, 쉬운 표현으로 작성:
1) 종목명(또는 티커)
2) 현재 상태 요약
3) 기술적 흐름 (MA20, MA60, RSI를 해석)
4) 최근 이슈 요약
5) 리스크와 주의사항
6) 종합 의견: 관심 / 관망 / 주의 (이유 포함)
7) 마지막 줄에 반드시 정확히 아래 문구 추가:
이 결과는 투자 권유가 아닌 참고용 정보입니다.
"""

    response = client.responses.create(
        model=model_name,
        input=prompt,
        temperature=0.2,
    )

    return response.output_text.strip()
