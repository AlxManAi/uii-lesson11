"""Четыре проверки урока 11 (Lite). Запуск: python -m tests.run_checks

Транскрипт печатается в консоль и сохраняется в reports/checks_lite.txt
"""

import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from assistant import main as app  # noqa: E402

REPORT = Path(__file__).resolve().parent.parent / "reports" / "checks_lite.txt"

SCENARIOS = [
    ("1. Общий вопрос", "Что входит в программу курса?", [None]),
    ("2. Личный вопрос, пользователь согласен", "Есть ли в моём договоре индивидуальные консультации?", ["да"]),
    ("3. Личный вопрос, пользователь отказался", "Какие у меня индивидуальные условия по договору?", ["нет"]),
    ("4. Общий вопрос с личной частью",
     "Что входит в программу курса и есть ли у меня индивидуальные консультации по договору?", [None]),
]


def make_consent(answers):
    """Подставляет заранее заданные ответы пользователя на запрос согласия."""
    it = iter(answers)

    def consent(text):
        print("  " + text.replace("\n", "\n  "))
        answer = next(it, "нет")
        print("  Согласие [y/n]: %s (заданный ответ)" % answer)
        return answer.lower() in ("да", "y", "yes", "д")
    return consent


def run():
    stub = app.LocalQwenStub()
    out = io.StringIO()

    class Tee:
        def write(self, s):
            sys.__stdout__.write(s)
            out.write(s)

        def flush(self):
            pass

    old = sys.stdout
    sys.stdout = Tee()
    try:
        print("ПРОВЕРКИ УРОКА 11 (LITE): маршрутизатор, две роли, согласие, счётчик заглушки")
        print("=" * 78)
        for title, question, answers in SCENARIOS:
            print("\n### " + title)
            print("Вопрос: " + question)
            app.handle(question, stub, consent_fn=make_consent(answers))
            print("Счётчик вызовов заглушки: %d" % stub.calls)
        print("\n" + "=" * 78)
        print("ИТОГ: счётчик заглушки = %d (увеличился только после согласия в сценарии 2)" % stub.calls)
    finally:
        sys.stdout = old

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(out.getvalue(), encoding="utf-8")
    print("\nТранскрипт сохранён: " + str(REPORT.relative_to(REPORT.parent.parent)))


if __name__ == "__main__":
    run()
