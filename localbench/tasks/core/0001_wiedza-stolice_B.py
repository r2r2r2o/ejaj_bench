"""wiedza-stolice — Stolice państw (4 fakty)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import keyed_pairs, Task, register

_T: list[Task] = [
    Task(
        key="wiedza-stolice", domain="wiedza", difficulty=1,
        title="Stolice państw (4 fakty)",
        prompt=(
            "Podaj stolice następujących państw: Australia, Kanada, Brazylia, Indie.\n"
            "Format: dokładnie cztery linie, każda `Państwo: stolica`."
        ),
        max_tokens=200,
        # WADA #78 (ocena zewnętrzna, core.py:19-27): `any_group` dawała 1.0
        # za odpowiedź przypisującą KAŻDĄ stolicę do złego państwa. Teraz
        # oceniamy relację klucz→wartość, nie obecność słów.
        evaluator=keyed_pairs([
            (["australia"], ["canberra"]),
            (["kanada", "canada"], ["ottawa"]),
            (["brazylia", "brasil", "brazil"], ["brasilia"]),
            (["indie", "india"], ["new delhi", "delhi"]),
        ]),
        expect="Australia: Canberra\nKanada: Ottawa\nBrazylia: Brasília\nIndie: New Delhi",
    )
]


def fill() -> None:
    register(_T)
