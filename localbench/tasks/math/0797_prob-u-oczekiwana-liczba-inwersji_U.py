"""prob-u-oczekiwana-liczba-inwersji — Probabilistyka: ile par w złej kolejności (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prob-u-oczekiwana-liczba-inwersji", domain="probabilistyka",
             difficulty=5,
             title="Probabilistyka: ile par w złej kolejności (U)",
             prompt=(
                 "Losowa permutacja n elementów. Student twierdzi, że „skoro średnio połowa par "
                 "jest w dobrej kolejności, to inwersji jest około n²/4”. Policz wartość "
                 "oczekiwaną liczby inwersji i wyjaśnij, skąd bierze się wynik — oraz dlaczego "
                 "nie jest to n²/4."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["n(n-1)/4", "n(n−1)/4", "n(n - 1)/4", "n·(n-1)/4"],
                 ["1/2", "połow", "polow", "jedna druga"],
                 ["złej kolejnoś", "zlej kolejnos", "zła kolejn", "zla kolejn", "odwrócon",
                  "odwrocon"],
                 ["liniowoś", "liniowos", "liniowo", "wskazówk", "wskazowk",
                  "wartość oczekiwana sumy", "wartosc oczekiwana sumy"],
                 ["n(n-1)/2", "n(n−1)/2", "nie n²/4", "nie n^2/4", "około n²/4"],
             ]),
             solution=(
                 "Poprawna odpowiedź to n(n−1)/4, a nie n²/4. Rozumowanie: w permutacji jest "
                 "n(n−1)/2 PAR elementów, a w LOSOWEJ permutacji każda PARA jest w złej "
                 "kolejności z prawdopodobieństwem 1/2 — symetria, bo oba porządki są równie "
                 "prawdopodobne. Z LINIOWOŚCI WARTOŚCI OCZEKIWANEJ (która nie wymaga "
                 "niezależności!) suma oczekiwanych wartości po parach daje "
                 "(n(n−1)/2) · (1/2) = n(n−1)/4. Dla dużych n to około n²/4 minus poprawka "
                 "liniowa — stąd pokusa, żeby napisać n²/4; różnica jest rzędu n/4, co przy "
                 "n = 100 daje 2475 wobec 2500, a przy małych n jest znacząca. Uwaga na "
                 "drugą część rozumowania studenta: zdanie „średnio połowa par jest w dobrej "
                 "kolejności” jest POPRAWNE, ale nie prowadzi do n²/4, bo liczba par to "
                 "n(n−1)/2, a nie n²/2 — mylenie liczby par z kwadratem liczby elementów to "
                 "typowy błąd kombinatoryczny. Kluczowa technika: zamiast liczyć rozkład "
                 "inwersji (skomplikowany), rozłożyć zmienną na wskaźniki po parach i użyć "
                 "liniowości — działa nawet wtedy, gdy składniki są ZALEŻNE."
             ),
             expect="E[inwersji] = n(n−1)/4 z liniowości: n(n−1)/2 par × 1/2. To nie n²/4.")
]


def fill() -> None:
    register(_T)
