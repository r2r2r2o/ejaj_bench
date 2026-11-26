"""mat-lotto — Matematyka: kombinatoryka (lotto)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _lotto(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").replace(" ", "").replace("\u00a0", "").replace(",", "")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    ok = "13983816" in body or "13.983.816" in body or "13983816" in body
    return (1.0 if ok else 0.0), ("13 983 816" if ok else f"oczekiwano 13 983 816, jest {body[:60]!r}")

_T: list[Task] = [
    Task(key="mat-lotto", domain="matematyka", difficulty=3, lang="pl", title="Matematyka: kombinatoryka (lotto)",
         prompt=("Ile jest możliwych wyników 6 liczb z 49 (kolejność nieważna)? Podaj liczbę. "
                 "Format: `Wyników: <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _lotto(t),
         expect="13 983 816 = C(49,6) = 49!/(6!·43!).")
]


def fill() -> None:
    register(_T)
