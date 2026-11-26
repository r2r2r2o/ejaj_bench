"""v-top-kombinatoryka-stol — Matematyka: 8 osób przy okrągłym stole, dwie nie obok siebie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-kombinatoryka-stol", domain="matematyka", difficulty=4,
             title="Matematyka: 8 osób przy okrągłym stole, dwie nie obok siebie",
             prompt=(
                 "Na ile sposobów można posadzić 8 osób przy okrągłym stole, jeśli dwie konkretne "
                 "osoby NIE mogą siedzieć obok siebie? Układy utożsamiamy przy obrocie stołu. "
                 "Format: `Układów: <liczba>`"
             ),
             max_tokens=700,
             evaluator=number_is(3600),
             expect="3600. Wszystkich ustawień przy okrągłym stole jest (8−1)! = 5040. "
                    "Zakazanych (te dwie obok siebie): sklejamy je w parę — (7−1)! · 2 = 1440. "
                    "Zostaje 5040 − 1440 = 3600.",
             solution="Układów: 3600")
]


def fill() -> None:
    register(_T)
