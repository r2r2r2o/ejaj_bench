"""algorytmika-u-koszt-amortyzowany — Algorytmika: O(1) średnio, O(n) w jednym wywołaniu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.partial_review import partial_review

_T: list[Task] = [
    Task(key="algorytmika-u-koszt-amortyzowany", domain="algorytmika",
             difficulty=5,
             title="Algorytmika: O(1) średnio, O(n) w jednym wywołaniu (U)",
             prompt=(
                 "Dodawanie do tablicy dynamicznej jest „O(1)”, ale jedno z tysięcy dodań trwa "
                 "zauważalnie długo. Student twierdzi, że „złożoność jest stała, więc skok jest "
                 "niemożliwy”. Wyjaśnij, co znaczy koszt amortyzowany, i policz, ile pracy "
                 "przypada średnio na jedno dodanie przy podwajaniu pojemności."
             ),
             max_tokens=1050,
             evaluator=partial_review(must_have([
                 ["amortyzowan", "amortyzacj", "amortized", "uśrednion", "usrednion", "łącznie",
                  "lacznie"],
                 ["najgorsz", "najgorszy", "pesymistyczn", "pojedyncz", "jedno wywołanie"],
                 ["2", "dwóch operacj", "dwóch operacji", "dwa razy", "stał"],
                 ["kopiowan", "przepis", "przeniesien", "przenoszen", "realokacj", "realokacj"],
                 ["podwojen", "podwojen", "dwukrotn", "x2", "×2", "1,2", "współczynnik"],
             ]), 'copies'),
             solution=(
                 "Koszt amortyzowany to koszt łączny serii podzielony przez liczbę operacji, "
                 "a nie gwarancja stałego kosztu każdej z nich. Przy podwojeniu pojemności "
                 "jedno dodanie może wymagać realokacji i kopiowania O(n) elementów. "
                 "Przy pojemności początkowej 1 i n dodatnich dodaniach suma kopii jest "
                 "mniejsza niż 2n, a wraz z n zapisami całkowity koszt mniejszy niż 3n. "
                 "Dla n = 5 kopie wynoszą 1 + 2 + 4 = 7, czyli nie mniej niż n; "
                 "jeśli n jest potęgą dwóch, suma kopii wynosi n - 1. "
                 "Zatem w dowolnym takim prefiksie średni koszt amortyzowany jest stały O(1), "
                 "choć pojedyncze dodanie w najgorszym przypadku kosztuje O(n)."
             ),
             expect="Amortyzowane O(1) = uśrednienie serii; pojedyncze dodanie może być O(n) przy "
                    "realokacji. Suma kopii < 2n. Najgorszy przypadek nadal O(n).")
]


def fill() -> None:
    register(_T)
