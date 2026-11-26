"""pl-czesci-mowy — Części mowy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="pl-czesci-mowy", domain="polski", difficulty=2,
        title="Części mowy",
        prompt=(
            "W zdaniu: 'Szybki kot wczoraj zjadł dwa smaczne obiady.' wskaż części mowy dla wyrazów: "
            "szybki, wczoraj, dwa. Format: `szybki: ..., wczoraj: ..., dwa: ...`."
        ),
        max_tokens=250,
        evaluator=any_group([["przymiotnik"], ["przysłówek", "przyslowek"], ["liczebnik"]]),
        expect="przymiotnik, przysłówek, liczebnik",
    )
]


def fill() -> None:
    register(_T)
