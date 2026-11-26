"""zagadka-sprzedawca — Zagadka: czapka i kurtka

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="zagadka-sprzedawca", domain="logika", difficulty=2, lang="pl", tags=["zagadka"],
        title="Zagadka: czapka i kurtka",
        prompt=(
            "Czapka i kurtka kosztują razem 110 zł. Kurtka jest o 100 zł droższa od czapki. "
            "Ile kosztuje czapka? Format: `Czapka: <kwota> zł`."
        ),
        max_tokens=250,
        evaluator=number_is(5),
        expect="5 zł (kurtka 105 zł)",
    )
]


def fill() -> None:
    register(_T)
