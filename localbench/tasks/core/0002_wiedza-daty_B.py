"""wiedza-daty — Daty historyczne (3 fakty)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import ordered_years, Task, register

_T: list[Task] = [
    Task(
        key="wiedza-daty", domain="wiedza", difficulty=1,
        title="Daty historyczne (3 fakty)",
        prompt=(
            "Podaj same liczby, każdą w nowej linii, bez komentarza:\n"
            "1) Rok przystąpienia Polski do Unii Europejskiej.\n"
            "2) Rok upadku muru berlińskiego.\n"
            "3) Rok lądowania człowieka na Księżycu."
        ),
        max_tokens=150,
        # WADA #79 (ocena zewnętrzna, core.py:28-36): `any_group` dawała 1.0
        # za lata w DOWOLNEJ kolejności (np. odwrócone 1969/1989/2004).
        evaluator=ordered_years(["2004", "1989", "1969"]),
        expect="2004\n1989\n1969",
    )
]


def fill() -> None:
    register(_T)
