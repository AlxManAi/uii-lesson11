"""Помощник учебного центра «Знание+»: маршрутизатор и две роли.

Лайт, урок 11 курса «Разработка AI-агентов на Codex».
Публичный маршрут — «Общий консультант» (GPT через внешний API, открытая программа).
Локальный маршрут — «Помощник по личным условиям» (личный договор, заглушка Qwen).
"""

from .router import classify
from .documents import public_document
from . import general_consultant
from .personal_assistant import handle_private

__all__ = ["classify", "public_document", "general_consultant", "handle_private"]
