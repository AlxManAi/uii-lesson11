"""Помощник по личным условиям: закрытый документ обрабатывается ТОЛЬКО после согласия."""

from .documents import private_document


def handle_private(question: str, stub, ask_consent) -> dict:
    """Показывает источник и спрашивает согласие ПЕРЕД обработкой личного документа.

    ask_consent(источник) -> True (разрешаю) / False (отказ).
    При отказе заглушка не вызывается, её счётчик не меняется.
    """
    doc = private_document()
    consent_text = (
        "Источник: %s — «%s» (личный документ, внешнему API не передаётся).\n"
        "Разрешаете обработать личный документ локальным маршрутом (Заглушка Qwen)?" % (doc["path"], doc["title"])
    )
    allowed = ask_consent(consent_text)
    if not allowed:
        return {
            "text": "Обработка личного документа отменена по вашему выбору. Заглушка не вызывалась.",
            "called": False,
            "consent": False,
            "source": doc["path"],
            "model": "Заглушка Qwen (не вызывалась)",
            "usage": None,
        }

    res = stub.answer(question, doc)
    return {
        "text": res["text"],
        "called": True,
        "consent": True,
        "source": doc["path"],
        "model": res["model"],
        "usage": res.get("usage"),
    }
