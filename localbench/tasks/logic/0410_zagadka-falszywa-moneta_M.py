"""zagadka-falszywa-moneta — Zagadka: minimalna liczba ważeń

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="zagadka-falszywa-moneta", domain="logika", difficulty=3, lang="pl", tags=["zagadka"],
        title="Zagadka: minimalna liczba ważeń",
        prompt=(
            "Masz 9 monet, jedna jest lżejsza. Waga szalkowa pozwala porównać dwie grupy. "
            "Jaka jest MINIMALNA liczba ważeń gwarantująca znalezienie fałszywej monety? Format: `Ważenia: <liczba>`."
        ),
        max_tokens=400,
        evaluator=number_is(2),
        expect="2 (3 grupy po 3 — trójkowe dzielenie)",
    )
]


def fill() -> None:
    register(_T)
