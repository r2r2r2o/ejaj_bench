"""pl-skladnia — Analiza składniowa

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import contains_all, Task, register

_T: list[Task] = [
    Task(
        key="pl-skladnia", domain="polski", difficulty=3,
        title="Analiza składniowa",
        prompt=(
            "W zdaniu: 'Wczoraj wieczorem dziewczynka podarowała koleżance książkę.' wskaż podmiot, "
            "orzeczenie i dopełnienia. Format: `Podmiot: ..., Orzeczenie: ..., Dopełnienia: ...`."
        ),
        max_tokens=300,
        evaluator=contains_all(["dziewczynka", "podarowała", "koleżance", "książkę"]),
        expect="dziewczynka / podarowała / koleżance, książkę",
    )
]


def fill() -> None:
    register(_T)
