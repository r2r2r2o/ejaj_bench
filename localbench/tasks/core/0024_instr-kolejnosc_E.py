"""instr-kolejnosc — Wieloetapowa instrukcja

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="instr-kolejnosc", domain="instrukcje", difficulty=2,
        title="Wieloetapowa instrukcja",
        prompt=(
            "Wykonaj dokładnie w tej kolejności i wypisz TYLKO końcowy wynik:\n"
            "1) weź liczbę 7,\n2) pomnóż przez 6,\n3) odejmij 12,\n4) podziel przez 5."
        ),
        max_tokens=200,
        evaluator=number_is(6),
        expect="6",
    )
]


def fill() -> None:
    register(_T)
