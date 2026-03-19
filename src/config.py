from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    openai_api_key: str
    model_name: str = "gpt-4o-mini"
    max_retries: int = 2
    min_text_len_for_no_ocr: int = 180
    llm_max_chars: int = 12000
    ocr_cache_dir: Path = Path(".cache/ocr")


def load_settings() -> Settings:
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("OPENAI_API_KEY is not set. Add it to your environment or .env file.")

    model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip() or "gpt-4o-mini"
    max_retries = int(os.getenv("MAX_RETRIES", "2"))
    min_text_len = int(os.getenv("MIN_TEXT_LEN_FOR_NO_OCR", "180"))
    max_chars = int(os.getenv("LLM_MAX_CHARS", "12000"))
    ocr_cache_dir = Path(os.getenv("OCR_CACHE_DIR", ".cache/ocr"))

    return Settings(
        openai_api_key=api_key,
        model_name=model_name,
        max_retries=max_retries,
        min_text_len_for_no_ocr=min_text_len,
        llm_max_chars=max_chars,
        ocr_cache_dir=ocr_cache_dir,
    )
