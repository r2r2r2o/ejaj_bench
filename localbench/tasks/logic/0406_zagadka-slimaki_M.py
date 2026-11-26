"""zagadka-slimaki — Zagadka: ślimak na studni

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="zagadka-slimaki", domain="logika", difficulty=3, lang="pl", tags=["zagadka"],
        title="Zagadka: ślimak na studni",
        prompt=(
            "Ślimak wspina się po ścianie studni głębokiej na 10 m. W ciągu dnia wchodzi 3 m, w nocy zsuwa się "
            "2 m. Po ilu dniach wyjdzie ze studni? Format: `Dni: <liczba>`."
        ),
        max_tokens=300,
        evaluator=number_is(8),
        expect="8 dni (7 dni po 1 m + dzień 8: 3 m)",
    )
]


def fill() -> None:
    register(_T)
