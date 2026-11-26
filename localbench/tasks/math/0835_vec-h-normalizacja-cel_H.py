"""vec-h-normalizacja-cel — Wektory: po co normalizować (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-h-normalizacja-cel", domain="wektory", difficulty=3, tags=["edge", "statyczna"],
             title="Wektory: po co normalizować (hard)",
             prompt=(
                 "Po co normalizuje się wektor? Co się zachowuje, a co ginie, i kiedy to błąd?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["kierunek", "zwrot", "orientacj"],
                 ["długość", "dlugosc", "jednostkow", "długość jeden"],
                 ["traci", "ginie", "zatraca", "znika", "informacj o"],
                 ["zero", "zerow", "dzielenie przez", "nie można normalizować"],
             ]),
             solution=(
                 "Normalizacja zachowuje KIERUNEK i ZWROT, a sprowadza DŁUGOŚĆ do jedynki (wektor "
                 "jednostkowy). Traci się informację o DŁUGOŚCI — jeśli długość niosła znaczenie "
                 "(np. prędkość, siła, nakład), odwracalnie jej nie odzyskasz bez zapisania "
                 "skali. Błąd przy wektorze ZEROWYM: nie da się go znormalizować, bo dzielenie "
                 "przez zero."
             ),
             expect="Zachowuje kierunek, gubi długość; wektor zerowy nie da się znormalizować.")
]


def fill() -> None:
    register(_T)
