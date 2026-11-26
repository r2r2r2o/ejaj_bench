"""mat-hard-6-prawdopodobienstwo-urodzin — Matematyka: ile osób, by szansa na wspólną datę > 50%

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-hard-6-prawdopodobienstwo-urodzin", domain="matematyka", difficulty=4,
             title="Matematyka: ile osób, by szansa na wspólną datę > 50%",
             prompt=("W grupie osób szukamy pary z tą samą datą urodzin (zakładamy 365 dni i "
                     "równomierny rozkład). Ile osób wystarczy, by prawdopodobieństwo takiej "
                     "pary przekroczyło 50%? Podaj najmniejszą liczbę osób."),
             max_tokens=800,
             evaluator=number_is(23.0, tol=0.01),
             expect="23 osoby. P(para) = 1 − 365!/[(365−n)!·365^n]. Dla n=22 to 47,6%, dla n=23 — "
                    "50,7%. Pułapka polega na myśleniu o liczbie par (253), a nie o iloczynie "
                    "prawdopodobieństw braku kolizji.",
             solution="Liczba par C(n,2) = n(n−1)/2 i prawdopodobieństwo braku kolizji jako iloczyn. "
                      "Dla n=22: 47,6%; dla n=23: 50,73%. Najmniejsze n, przy którym przekracza "
                      "50%, to 23 osoby.")
]


def fill() -> None:
    register(_T)
