"""Настройки приложения. Ключи берутся только из переменных окружения."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = BASE_DIR / "docs"

PUBLIC_DOC = DOCS_DIR / "program_public.md"
PRIVATE_DOC = DOCS_DIR / "contract_private.md"

# GPT через внешний API (публичная ветка)
MODEL = "openai/gpt-4o-mini"
BASE_URL = os.environ.get("LLM_BASE_URL", "https://plusvibeapi.ru/v1")
API_KEY = os.environ.get("LLM_API_KEY", "")
TIMEOUT = 30
