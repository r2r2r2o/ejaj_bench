"""log-paradoks-stos — Logika: paradoks stosu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="log-paradoks-stos", domain="logika", difficulty=3, lang="pl", tags=["edge"],
         title="Logika: paradoks stosu",
         prompt=("Wyjaśnij paradoks stosu (sorites) w 3 zdaniach: gdzie leży błąd rozumowania i jak nazywa "
                 "się to zjawisko?"),
         max_tokens=400,
         evaluator=must_have([["dodanie jednego ziarna", "dodanie ziarna", "dodawanie ziarna", "tolerancj"],
                              ["nieostr", "rozmyt", "fuzzy", "graniczn"],
                              ["sorites", "stos"]]),
         expect="Sorites: bezwarunkowe założenie, że dodanie jednego ziarna nigdy nie zmienia statusu stosu, prowadzi do paradoksu; predykat jest nieostry.")
]


def fill() -> None:
    register(_T)
