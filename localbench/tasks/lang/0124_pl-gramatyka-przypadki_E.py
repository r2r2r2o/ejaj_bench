"""pl-gramatyka-przypadki — Przypadki: odmiana rzeczownika

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import contains_all, Task, register

_T: list[Task] = [
    Task(
        key="pl-gramatyka-przypadki", domain="polski", difficulty=2,
        title="Przypadki: odmiana rzeczownika",
        prompt=(
            "Odmień rzeczownik `kot` przez przypadki (mianownik, dopełniacz, celownik, biernik, narzędnik, "
            "miejscownik, wołacz). Format: `M: ..., D: ..., C: ..., B: ..., N: ..., Ms: ..., W: ...`."
        ),
        max_tokens=250,
        evaluator=contains_all(["kot", "kota", "kotu", "kotem", "kocie"]),
        expect="kot, kota, kotu, kota, kotem, kocie, kocie",
    )
]


def fill() -> None:
    register(_T)
