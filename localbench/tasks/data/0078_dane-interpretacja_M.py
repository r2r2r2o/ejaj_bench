"""dane-interpretacja — Interpretacja wyników A/B

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _eval_ab(text: str) -> tuple[float, str]:
    import re
    body = (text or "").lower().replace('`', '')
    mentions_p = "istotn" in body
    correct_stance = bool(re.search(r"(?:brak|nie ma) podstaw (?:do|by|aby)|nie można stwierdzić|nie mozna stwierdzic|nie osiąga progu|nie osiagnal|nie została wykazana", body))
    next_step = any(x in body for x in ("potrzeba większa prób", "większej prób", "wiecej danych", "więcej danych", "więcej obserwacji", "wiecej obserwacji", "zebrać więcej", "zebrac wiecej", "dłuższ"))
    score = (0.2 * mentions_p + 0.4 * correct_stance + 0.4 * next_step)
    return score, f"istotność={mentions_p}, poprawny wniosek={correct_stance}, dalszy krok={next_step}"

_T: list[Task] = [
    Task(
        key="dane-interpretacja", domain="dane", difficulty=3, lang="pl",
        title="Interpretacja wyników A/B",
        prompt=(
            "Test A/B: grupa A (n=1000) konwersja 10%, grupa B (n=1000) konwersja 11%. p-value = 0.15, przyjmij poziom istotności 0,05.\n"
            "Czy można stwierdzić, że B jest lepsze? Odpowiedz jednym zdaniem i podaj praktyczny wniosek.\n"
            "Musisz użyć słów: `istotność` oraz `większa próba` albo `brak podstaw`."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_ab(text),
        expect=("Nie ma podstaw do uznania B za lepsze, bo różnica nie osiąga progu istotności statystycznej "
                "(p = 0,15 > 0,05); praktyczny wniosek: potrzeba większa próba, aby wykryć tak mały efekt."),
    )
]


def fill() -> None:
    register(_T)
