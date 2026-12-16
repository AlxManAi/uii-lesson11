"""Общий консультант: отвечает по ОТКРЫТОЙ программе через GPT (внешний API)."""

import json
import urllib.error
import urllib.request

from . import config


def answer(question: str, public_doc: dict) -> dict:
    """Отправляет во внешний API только открытый документ и сам вопрос."""
    if not config.API_KEY:
        return {
            "text": "(внешний API не вызван: не задана переменная окружения LLM_API_KEY)",
            "called": False,
            "model": config.MODEL,
            "usage": None,
        }

    system = (
        "Ты — общий консультант учебного центра «Знание+». Отвечай только по открытой "
        "программе курса, которую тебе дали. Если данных нет — скажи, что в открытой "
        "программе этого нет. Не выдумывай индивидуальные условия."
    )
    user = "ОТКРЫТАЯ ПРОГРАММА:\n" + public_doc["text"] + "\n\nВОПРОС: " + question

    body = json.dumps({
        "model": config.MODEL,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "temperature": 0.2,
        "max_tokens": 500,
    }).encode("utf-8")

    req = urllib.request.Request(
        config.BASE_URL.rstrip("/") + "/chat/completions",
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + config.API_KEY,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=config.TIMEOUT) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {
            "text": "(внешний API вернул ошибку %s: %s)" % (e.code, e.read()[:300]),
            "called": False,
            "model": config.MODEL,
            "usage": None,
        }
    except Exception as e:  # noqa: BLE001 — сеть/таймаут
        return {
            "text": "(внешний API недоступен: %s)" % e,
            "called": False,
            "model": config.MODEL,
            "usage": None,
        }

    text = data["choices"][0]["message"]["content"].strip()
    return {"text": text, "called": True, "model": config.MODEL, "usage": data.get("usage")}
