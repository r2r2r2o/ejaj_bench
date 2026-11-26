"""v-top-bayes-medyczny — Statystyka: test medyczny o czułości 99%

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-bayes-medyczny", domain="statystyka", difficulty=4,
             title="Statystyka: test medyczny o czułości 99%",
             prompt=(
                 "Chorobę ma 0,1% populacji. Test ma czułość 99% (wykrywa chorobę u chorych) "
                 "i swoistość 99% (daje negatyw u zdrowych). Pacjent z dodatnim wynikiem — jakie jest "
                 "prawdopodobieństwo, że naprawdę jest chory? Podaj w procentach. "
                 "Format: `P: <liczba>%`"
             ),
             max_tokens=400,
             evaluator=number_is(9.02, tol=0.05),
             expect="≈9,02%. Na 100 000 osób: 100 chorych, z tego 99 wykrytych; 99 900 zdrowych, "
                    "z tego 999 fałszywych alarmów. 99/(99+999) ≈ 0,0902. Pułapka: 99% to czułość "
                    "testu, nie prawdopodobieństwo choroby.",
             solution="P: 9.02%")
]


def fill() -> None:
    register(_T)
