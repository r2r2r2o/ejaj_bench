"""basic-mediana-3 — Statystyka: mediana (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="basic-mediana-3", domain="statystyka", difficulty=1, lang="pl", title="Statystyka: mediana (banalne)",
         # 4 elementy, nie 3: przy nieparzystej liczbie elementów mediana ZAWSZE jest jedną
         # z liczb podanych w treści, więc odpowiedź byłaby widoczna bez liczenia.
         prompt="Mediana zbioru 2, 5, 9, 14 wynosi? Format: `Mediana: <liczba>`.",
         max_tokens=150, evaluator=has_num(7, 1e-9, ["mediana", "7"]), expect="Mediana: 7.")
]


def fill() -> None:
    register(_T)
