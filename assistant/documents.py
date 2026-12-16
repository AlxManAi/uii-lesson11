"""Загрузка двух документов: открытого (публичного) и закрытого (личного)."""

from .config import PUBLIC_DOC, PRIVATE_DOC


def read_document(path):
    return path.read_text(encoding="utf-8")


def public_document():
    """Открытая программа курса — общие условия, можно передавать во внешний API."""
    return {
        "path": "docs/" + PUBLIC_DOC.name,
        "title": "Открытая программа курса",
        "text": read_document(PUBLIC_DOC),
        "private": False,
    }


def private_document():
    """Личный договор — закрытый документ, внешнему API не передаётся."""
    return {
        "path": "docs/" + PRIVATE_DOC.name,
        "title": "Личный договор обучающегося",
        "text": read_document(PRIVATE_DOC),
        "private": True,
    }
