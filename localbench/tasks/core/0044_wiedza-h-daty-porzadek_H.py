"""wiedza-h-daty-porzadek — Wiedza: kolejność wydarzeń (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-h-daty-porzadek", domain="wiedza", difficulty=3, tags=["edge", "statyczna"],
             title="Wiedza: kolejność wydarzeń (hard)",
             prompt=(
                 'Uporządkuj chronologicznie cztery wydarzenia: upadek Konstantynopola, odkrycie Ameryki, wynalezienie druku, rewolucja francuska. Podaj rok i wiek każdego z nich oraz wskaż, które dwa dzieli najmniej czasu.'
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['cztery wydarzenia w kolejności', 'kolejność: druk', 'druk, upadek', 'druk był pierwszy',
                  'najwcześniej druk'],
                 ['xv wiek', 'piętnasty', '15. wiek', '1440', '1453'],
                 ['xviii wiek', 'osiemnasty', '1789'],
                 ['najmniej czasu', 'najbliżej siebie', 'kilkadziesiąt lat', '1492'],
             ]),
             solution='Kolejność: wynalezienie DRUKU (Gutenberg, ok. 1440–1455, XV wiek), upadek KONSTANTYNOPOLA (1453, XV wiek), odkrycie AMERYKI (1492, XV wiek), REWOLUCJA FRANCUSKA (1789, XVIII wiek). Najwcześniej druk, więc druku i upadku Konstantynopola nie należy mylić. Najmniej czasu dzieli upadek Konstantynopola (1453) i odkrycie Ameryki (1492) — to zaledwie kilkadziesiąt lat w obrębie tego samego XV wieku.',
             expect="druk (~1440) → 1453 → 1492 → 1789. Druk przed upadkiem Konstantynopola.")
]


def fill() -> None:
    register(_T)
