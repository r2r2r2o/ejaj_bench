"""u-top-cantora-trojkaty — Matematyka: trójkąty pitagorejskie o obwodzie < 1000

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-cantora-trojkaty", domain="matematyka", difficulty=5,
             title="Matematyka: trójkąty pitagorejskie o obwodzie < 1000",
             prompt=(
                 "Ile jest trójkątów prostokątnych o bokach całkowitych i obwodzie MNIEJSZYM "
                 "niż 1000? Format: `Trójkątów: <liczba>`"
             ),
             max_tokens=900,
             evaluator=number_is(324),
             expect="324. Liczymy wszystkie trójki (a, b, c) z a² + b² = c², a ≤ b, a + b + c < 1000. "
                    "Uwaga na off-by-one: obwód DOKŁADNIE 1000 (np. 200-375-425) nie wchodzi.",
             solution="Trójkątów: 324")
]


def fill() -> None:
    register(_T)
