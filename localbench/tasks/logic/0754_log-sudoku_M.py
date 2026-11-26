"""log-sudoku — Logika: uzupełnij Sudoku

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _sudoku(text: str) -> tuple[float, str]:
    from localbench.util import numbers

    found = numbers(text or "")
    for v in found:
        if abs(v - 24) < 1e-9:
            return 1.0, "poprawnie 24 (45 − 21)"
    return 0.0, f"oczekiwano 24, znaleziono {found[:5]}"

_T: list[Task] = [
    Task(key="log-sudoku", domain="logika", difficulty=3, lang="pl",
         title="Logika: uzupełnij Sudoku",
         prompt=("Wiersz Sudoku ma już wpisane 1, 2, 3, 4, 5 i 6 (w dowolnych kolumnach). Ile wynosi suma "
                 "trzech brakujących cyfr w tym wierszu? Format: `Suma: <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _sudoku(t),
         expect="Suma: 24 — brakuje 7, 8, 9 (45 − 21 = 24).")
]


def fill() -> None:
    register(_T)
