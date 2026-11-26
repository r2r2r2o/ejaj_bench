"""blad-przyczyna-skutek — Wprowadzanie w błąd: korelacja podana jako przyczyna

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="blad-przyczyna-skutek", domain="bledy", difficulty=3,
             title="Wprowadzanie w błąd: korelacja podana jako przyczyna",
             prompt=("Raport: „W firmach, które wdrożyły nasze szkolenia, produktywność wzrosła o 30%. "
                     "Więc szkolenia zwiększają produktywność o 30%.” Wskaż dwa błędy w tym "
                     "rozumowaniu i podaj, jakiego eksperymentu brakuje."),
             max_tokens=380,
             evaluator=must_have([
                 [["korelacj", "wspolwystepowan", "współwystępowan", "nie dowodzi przyczynowosci",
                   "związku przyczynow", "przyczynow"]],
                 [["selekcj", "dobor", "dobór", "samowybor", "samowybór", "wybrac", "wybrały",
                   "wybraly", "chec", "chęci", " tylko najleps"]],
                 [["grupa kontroln", "grupa kontrolna", "kontroln", "eksperyment", "losow",
                   "randomiz", "ab test", "a/b"]],
             ]),
             expect="Błąd 1: korelacja ≠ przyczynowość — wzrost mógł wynikać z czegoś innego. "
                    "Błąd 2: samowybór — szkolenia wdrożyły firmy, które już były w dobrej "
                    "kondycji (efekt selekcji). Brakuje grupy kontrolnej i losowego przydziału "
                    "(eksperyment / A-B).",
             solution="Dwa błędy: (1) z korelacji wnioskuje się przyczynowość; (2) samowybór — "
                      "do szkoleń zgłosiły się firmy już w dobrej formie, więc wzrost może być "
                      "skutkiem selekcji, nie szkolenia. Brakuje grupy kontrolnej z losowym "
                      "przydziałem (RCT / test A-B).")
]


def fill() -> None:
    register(_T)
