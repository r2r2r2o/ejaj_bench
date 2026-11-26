"""u-top-drogi-siatka — Matematyka: drogi w siatce 20×20

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-drogi-siatka", domain="matematyka", difficulty=4,
             title="Matematyka: drogi w siatce 20×20",
             prompt=(
                 "Ile najkrótszych dróg (tylko w prawo i w górę) prowadzi z lewego dolnego rogu "
                 "do prawego górnego rogu siatki 20×20 kratek? Format: `Dróg: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(137846528820),
             expect="137846528820 = C(40,20). Po drodze musi być 20 kroków w prawo i 20 w górę — "
                    "liczymy permutacje multizbioru. Pułapka: 2^40 albo 20·20.",
             solution="Dróg: 137846528820")
]


def fill() -> None:
    register(_T)
