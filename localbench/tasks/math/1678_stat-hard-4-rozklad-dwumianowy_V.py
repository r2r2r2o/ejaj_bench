"""stat-hard-4-rozklad-dwumianowy — Statystyka: prawdopodobieństwo co najmniej jednego sukcesu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="stat-hard-4-rozklad-dwumianowy", domain="statystyka", difficulty=4,
             title="Statystyka: prawdopodobieństwo co najmniej jednego sukcesu",
             prompt=("Rzucasz kostką 10 razy. Jakie jest prawdopodobieństwo, że co najmniej raz "
                     "wypadnie szóstka? Podaj wynik w procentach z dokładnością do 0,1 p.p."),
             max_tokens=450,
             evaluator=number_is(83.8, tol=0.4),
             expect="≈83,8%. Łatwiej liczyć dopełnienie: (5/6)^10 ≈ 0,1615, więc 1 − 0,1615 "
                    "= 0,8385 → 83,8%. Pułapka: 10 × (1/6) = 166% — prawdopodobieństwo nie może "
                    "przekroczyć 100%, a suma zdarzeń się podwójnie liczy.",
             solution="P(co najmniej jedna szóstka) = 1 − P(zero szóstek) = 1 − (5/6)^10 "
                      "= 1 − 0,16151 = 0,8385 → 83,8%. Nie wolno sumować 10·(1/6), bo zdarzenia "
                      "się nakładają.")
]


def fill() -> None:
    register(_T)
