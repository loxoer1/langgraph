"""환경변수 및 앱 공통 설정을 관리하는 모듈입니다."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    """애플리케이션 설정 값을 담는 데이터 클래스."""

    openai_api_key: str
    model_name: str = "gpt-4o-mini"


def load_settings() -> Settings:
    """`.env` 파일을 읽고 설정 객체를 반환합니다.

    Returns:
        Settings: 앱 실행에 필요한 환경 설정

    Raises:
        ValueError: OPENAI_API_KEY가 비어있는 경우
    """

    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip() or "gpt-4o-mini"

    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY가 설정되지 않았습니다. .env 파일 또는 시스템 환경변수에 값을 넣어주세요."
        )

    return Settings(openai_api_key=api_key, model_name=model_name)
