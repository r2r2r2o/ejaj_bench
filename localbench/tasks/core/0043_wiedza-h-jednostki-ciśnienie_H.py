"""wiedza-h-jednostki-ciśnienie — Wiedza: jednostki ciśnienia (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-h-jednostki-ciśnienie", domain="wiedza", difficulty=3, tags=["edge", "statyczna"],
             title="Wiedza: jednostki ciśnienia (hard)",
             prompt=(
                 'Jedna jednostka ciśnienia równa się stu tysiącom paskali i około 0,987 atmosfery — o jakiej jednostce mowa? Skąd biorą się różne jednostki ciśnienia i w jakiej dziedzinie używa się skali z przedrostkiem hekto?'
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['bar', 'jednostka to bar', 'mowa o barze'],
                 ['100 000 pa', '100000 pa', '10^5 pa'],
                 ['0,987', 'atm'],
                 ['meteorolog', 'prognoz', 'pogod'],
             ]),
             solution=(
                 "1 bar = 100 000 Pa (10^5 Pa) ≈ 0,987 ATM, czyli prawie jedna ATMOSFERA. "
                 "Pochodzenie: PASKAL to jednostka SI (N/m²), a bar i atmosfera to jednostki "
                 "praktyczne z historii (ciśnienie powietrza na poziomie morza). Dziś w prognozie "
                 "POGODY używa się HEKTOPASKALI (hPa) — 1013 hPa to typowe ciśnienie, a barometry "
                 "pokazują właśnie hPa."
             ),
             expect="1 bar = 100 000 Pa ≈ 0,987 atm; hPa w meteorologii.")
]


def fill() -> None:
    register(_T)
