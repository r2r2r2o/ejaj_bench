"""v-top-wiek-ojciec-syn — Matematyka: wiek ojca i syna (układ równań)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-wiek-ojciec-syn", domain="matematyka", difficulty=4,
             title="Matematyka: wiek ojca i syna (układ równań)",
             prompt=(
                 "Ojciec jest obecnie trzy razy starszy od syna. Za 12 lat będzie od niego "
                 "dwa razy starszy. Ile lat ma obecnie ojciec? Format: `Ojciec: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(36),
             expect="36 lat. Układ: o = 3s oraz o + 12 = 2(s + 12). Stąd 3s + 12 = 2s + 24, "
                    "czyli s = 12 i o = 36. Sprawdzenie: 48 = 2 · 24. Pułapka: 24 (syn) "
                    "podawany zamiast ojca.",
             solution="Ojciec: 36")
]


def fill() -> None:
    register(_T)
