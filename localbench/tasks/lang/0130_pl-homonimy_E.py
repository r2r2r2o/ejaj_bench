"""pl-homonimy — Rozróżnienie znaczeń (polisemia)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="pl-homonimy", domain="polski", difficulty=2,
        title="Rozróżnienie znaczeń (polisemia)",
        prompt=(
            "Wyraz `zamek` może znaczyć co najmniej trzy rzeczy. Podaj trzy różne znaczenia, "
            "każde w osobnej linii, bez powtórzeń."
        ),
        max_tokens=250,
        evaluator=any_group([["drzwi", "budowl", "fortec", "warown"], ["suwak", "kurtk", "spodni"], ["broni", "bron", "pistolet", "karabin"]]),
        expect="1) budowla obronna, 2) suwak w kurtce, 3) mechanizm w broni palnej",
    )
]


def fill() -> None:
    register(_T)
