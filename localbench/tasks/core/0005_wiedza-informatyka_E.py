"""wiedza-informatyka — Pojęcia informatyczne

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="wiedza-informatyka", domain="wiedza", difficulty=2, tags=["it"],
        title="Pojęcia informatyczne",
        prompt=(
            "Zdefiniuj jednym zdaniem każdy termin, każdy w nowej linii:\n"
            "1) idempotentność operacji, 2) złożoność O(n log n), 3) DLACZEGO indeks w bazie danych przyspiesza SELECT."
        ),
        max_tokens=300,
        evaluator=any_group([["wielokrotn"], ["sortowan", "dziel", "logarytm", "drzew", "heap"], ["skróc", "szybciej", "bez skanow", "struktura", "b-drzew", "b-tree"]]),
        expect=("1) Idempotentność: wielokrotne wykonanie daje ten sam skutek. "
                "2) O(n log n): złożoność sortowania przez dzielenie i łączenie. "
                "3) Indeks przyspiesza, bo zamiast skanować tabelę, baza szuka w strukturze drzewa (B-drzewo)."),
    )
]


def fill() -> None:
    register(_T)
