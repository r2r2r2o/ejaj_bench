"""mat-zaokraglanie — Pułapka: zaokrąglanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _rounding(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    # Wynik jest podawany na początku, a 2.68 może wystąpić dalej jako
    # wartość oczekiwana przy dziesiętnym ROUND_HALF_UP.
    first = re.search(r"(?<![\d.,])2[.,]6[78](?!\d)", body)
    result = bool(first and first.group().replace(",", ".") == "2.67")
    reason = any(w in body for w in ("binarn", "float", "reprezent", "ieee", "poniżej", "ponizej", "niedokład", "niedoklad"))
    decimal = any(w in body for w in ("decimal", "quantize"))
    score = (int(result) + int(reason) + int(decimal)) / 3
    # Sam opis binarnego float i Decimal nie rekompensuje błędnego wyniku.
    if not result:
        score = min(score, 0.5)
    return score, f"wynik={'ok' if result else 'NIE'} | powód={'ok' if reason else 'NIE'} | decimal={'ok' if decimal else 'NIE'}"

_T: list[Task] = [
    Task(key="mat-zaokraglanie", domain="matematyka", difficulty=2, lang="pl", title="Pułapka: zaokrąglanie",
         prompt=("Ile to `round(2.675, 2)` w Pythonie i dlaczego nie 2.68? Podaj wynik oraz jak poprawnie "
                 "zaokrąglić do pieniędzy (jedna funkcja/moduł)."),
         max_tokens=500,
         evaluator=lambda t, _="": _rounding(t),
         expect="2.67 — 2.675 nie jest dokładnie reprezentowalne i wypada odrobinę poniżej. Do pieniędzy: "
                "`decimal.Decimal`, `quantize(Decimal('0.01'), ROUND_HALF_UP)`.")
]


def fill() -> None:
    register(_T)
