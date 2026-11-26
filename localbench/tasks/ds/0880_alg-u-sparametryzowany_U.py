"""alg-u-sparametryzowany — Algorytmy: parametr, który czyni problem łatwym

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.partial_review import partial_review

_T: list[Task] = [
    Task(key="alg-u-sparametryzowany", domain="algorytmy", difficulty=5,
             tags=["statyczna"],
             title="Algorytmy: parametr, który czyni problem łatwym",
             prompt=(
                 "Problem jest NP-trudny, ale interesują cię przypadki o małym parametrze "
                 "strukturalnym. Wyjaśnij ideę parametryzacji, podaj dwa przykłady "
                 "parametrów i porównaj klasy FPT i XP pod względem zależności czasu "
                 "od rozmiaru wejścia n oraz parametru k."
             ),
             max_tokens=800,
             evaluator=partial_review(must_have([
                 ["fpt", "fixed-parameter"],
                 ["xp"],
                 ["f(k)", "f (k)"],
                 ["n^c", "n^{c}", "nᶜ", "wykładnik niezależny", "wykladnik niezalezny", "stały wykładnik", "stalym wykladnik"],
                 ["n^{f(k)}", "n^f(k)", "wykładnik zależny od k", "wykladnik zalezn", "parametr w wykładniku", "parametr w wykladniku"],
                 ["treewidth", "szerokoś", "szerokosc", "vertex cover", "pokrycia wierzchołk", "pokrycia wierzcholk", "stopień", "stopien"],
             ]), 'fpt_xp'),
             solution=(
                 "Złożoność parametryzowana bada czas w zależności od rozmiaru n i parametru k. "
                 "FPT dopuszcza czas O(f(k)·n^c), gdzie c jest stałe niezależnie od k; "
                 "XP dopuszcza czas n^{f(k)}, a więc wykładnik może zależeć od k. "
                 "Przykładowe parametry to szerokość drzewowa (treewidth) oraz rozmiar "
                 "pokrycia wierzchołkowego (vertex cover). Małe k może pozwolić na szybkie "
                 "rozwiązanie, choć zależy to także od funkcji f i stałych."
             ),
             expect="FPT: f(k)·n^c, c niezależne od k; XP: n^{f(k)}. Np. treewidth i rozmiar vertex cover.")
]


def fill() -> None:
    register(_T)
