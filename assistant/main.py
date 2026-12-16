"""Консольный чат помощника учебного центра. Запуск: python -m assistant.main"""

import sys

from . import documents, general_consultant, router
from .local_stub import LocalQwenStub
from .personal_assistant import handle_private

MIXED_REPLY = (
    "Уточнение: в вопросе есть общая часть (про открытую программу) и личная (про ваш договор).\n"
    "  Общая часть: задайте вопрос про программу отдельно — отвечу по открытому документу.\n"
    "  Личная часть: обрабатывается только локальной веткой и только после вашего согласия.\n"
    "  Личные данные во внешний API не передавались."
)
CLARIFY_REPLY = (
    "Уточните, пожалуйста: вопрос про открытую программу курса или про условия вашего личного договора?"
)


def ask_consent(text):
    """Согласие пользователя на обработку личного документа: y/да — да, n/нет — нет."""
    print("  " + text.replace("\n", "\n  "))
    while True:
        choice = input("  Согласие [y/n]: ").strip().lower()
        if choice in ("y", "yes", "д", "да"):
            return True
        if choice in ("n", "no", "н", "нет"):
            return False
        print("  Ответьте y или n.")


def show_selection(sel):
    print("ВЫБРАНО: маршрут=%s | роль=%s | источник=%s | модель=%s | причина: %s" % (
        sel["route"], sel["role"], sel["source"], sel["model"], sel["reason"]))


def handle(question, stub, consent_fn=ask_consent):
    """Обработка одной реплики. consent_fn(текст_согласия) -> True/False."""
    sel = router.classify(question)
    show_selection(sel)

    if sel["route"] == "public":
        res = general_consultant.answer(question, documents.public_document())
        print("ОТВЕТ [%s]: %s" % (res["model"], res["text"]))
        return res

    if sel["route"] == "private":
        res = handle_private(question, stub, consent_fn)
        print("ОТВЕТ [%s]: %s" % (res["model"], res["text"]))
        return res

    if sel["route"] == "mixed":
        print("ОТВЕТ [Уточнение]: " + MIXED_REPLY)
        return {"text": MIXED_REPLY, "called": False, "model": "не вызывается"}

    print("ОТВЕТ [Уточнение]: " + CLARIFY_REPLY)
    return {"text": CLARIFY_REPLY, "called": False, "model": "не вызывается"}


def main():
    stub = LocalQwenStub()
    print("Помощник учебного центра «Знание+». Вопрос по программе или личному договору.")
    print("Команды: «счётчик» — вызовы заглушки, «выход» — завершить.")
    while True:
        try:
            question = input("\nВопрос> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not question:
            continue
        if question.lower() in ("выход", "exit", "quit"):
            break
        if "счётчик" in question.lower():
            print("Счётчик вызовов заглушки: %d" % stub.calls)
            continue
        handle(question, stub)
        print("Счётчик вызовов заглушки: %d" % stub.calls)


if __name__ == "__main__":
    sys.exit(main())
