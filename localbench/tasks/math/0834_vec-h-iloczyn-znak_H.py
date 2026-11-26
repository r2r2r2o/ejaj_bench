"""vec-h-iloczyn-znak — Wektory: znak iloczynu skalarnego (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-h-iloczyn-znak", domain="wektory", difficulty=3, tags=["edge", "statyczna"],
             title="Wektory: znak iloczynu skalarnego (hard)",
             prompt=(
                 "Co oznacza dodatni, a co ujemny iloczyn skalarny? Podaj interpretację geometryczną "
                 "i związek z kątem."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["cos", "cosinus"],
                 ["ostr", "ostry", "mniej niż 90", "mniej niz 90", "< 90"],
                 ["rozwart", "rozwarty", "więcej niż 90", "wiecej niz 90", "> 90"],
                 ["rzut", "projekcj", "składow", "skladow"],
             ]),
             solution=(
                 "Iloczyn skalarny to |a||b|·COS(kąta), więc jego znak zależy od cosinusa. DODATNI "
                 "oznacza kąt OSTRY (mniej niż 90°), ZERO — kąt prosty, UJEMNY — kąt ROZWARTY "
                 "(więcej niż 90°). Geometrycznie iloczyn mierzy, jak duży jest RZUT jednego "
                 "wektora na kierunek drugiego: przy kącie rozwartym rzut wypada przeciwnie."
             ),
             expect="Dodatni = kąt ostry, zero = prosty, ujemny = rozwarty; miara rzutu.")
]


def fill() -> None:
    register(_T)
