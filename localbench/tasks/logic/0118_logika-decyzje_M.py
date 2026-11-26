"""logika-decyzje — Decyzja według reguł biznesowych

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

_T: list[Task] = [
    Task(
        key="logika-decyzje", domain="logika", difficulty=3,
        title="Decyzja według reguł biznesowych",
        prompt=(
            "Reguły (mają pierwszeństwo od góry):\n"
            "1. Jeśli klient jest zablokowany → odrzuć.\n"
            "2. Jeśli kwota > 10 000 → eskaluj.\n"
            "3. Jeśli klient ma historię spłat → zatwierdź.\n"
            "4. W przeciwnym razie → eskaluj.\n"
            "Klient: zablokowany=NIE, kwota=25000, historia spłat=TAK.\n"
            "Jaka jest decyzja? Format: `Decyzja: <zatwierdź/odrzuć/eskaluj>`."
        ),
        max_tokens=300,
        evaluator=matches(r"decyzja:\s*eskaluj"),
        expect="Decyzja: eskaluj, ponieważ kwota 25000 przekracza 10000 (reguła 2 ma pierwszeństwo przed regułą 3).",
    )
]


def fill() -> None:
    register(_T)
