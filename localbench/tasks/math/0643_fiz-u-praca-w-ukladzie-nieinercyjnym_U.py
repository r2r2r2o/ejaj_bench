"""fiz-u-praca-w-ukladzie-nieinercyjnym — Fizyka: praca w układzie, który nie jest inercjalny (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-u-praca-w-ukladzie-nieinercyjnym", domain="fizyka", difficulty=5,
             tags=["edge"],
             title="Fizyka: praca w układzie, który nie jest inercjalny (U)",
             prompt=(
                 "W wagonie przyspieszającym poziomo wisi na nitce kulka. Pasażer twierdzi, że "
                 "na kulkę działa siła odśrodkowa w tył, więc nitka odchyla się do tyłu. Fizyk "
                 "stojący na peronie mówi, że żadnej takiej siły nie ma. Wyjaśnij oba opisy, "
                 "wskaż, który jest „prawdziwy”, i policz kąt odchylenia."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ["bezwładn", "bezwladn", "inercjaln", "nieinercjaln", "układzie odniesienia",
                  "ukladzie odniesienia"],
                 ["siła pozorn", "sila pozorn", "pozorn", "fikcyj", "bezwładnoś", "bezwladnos"],
                 ["nitk", "napin", "napięci", "napieci", "składow", "skladow"],
                 ["arctan", "tg", "tan", "a/g", "a / g", "g·tg", "kąt", "kat"],
                 ["równowag", "rownowag", "wypadkow", "wypadkow", "pozorny"],
             ]),
             solution=(
                 "Opis na PERONIE jest w układzie INERCJALNYM i jest „prawdziwy”: na kulkę "
                 "działają tylko ciężkość i NAPIĘCIE NITKI. Kulka przyspiesza razem z wagonem, "
                 "więc wypadkowa tych dwóch sił jest pozioma i równa `m·a` — dlatego nitka "
                 "odchyla się DO TYŁU względem wagonu (składowa pozioma NAPINĘCIA daje "
                 "przyspieszenie). W opisie PASAŻERA, w układzie NIEINERCJALNYM, trzeba dodać "
                 "SIŁĘ POZORNĄ (bezwładności) `−m·a`, i wtedy kulka jest w RÓWNOWADZE (wypadkowa "
                 "zerowa) — stąd wrażenie „siły do tyłu”. Obie relacje są poprawne, ale siła "
                 "POZORNA istnieje tylko w nieinercjalnym opisie; nie ma źródła w żadnym "
                 "oddziaływaniu. Kąt: `tg θ = a/g`, czyli `θ = ARCTAN(a/g)` — dla `a = g/2` to "
                 "około 26,6°, a dla `a = g` — 45°."
             ),
             expect="Peron: inercjalny, tylko ciężkość i naciąg; pasażer: siła pozorna/bezwładności "
                    "i równowaga; kąt arctan(a/g).")
]


def fill() -> None:
    register(_T)
