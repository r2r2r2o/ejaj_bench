"""stat-hard-2-wariancja — Statystyka: wariancja z próby vs z populacji

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="stat-hard-2-wariancja", domain="statystyka", difficulty=3,
             title="Statystyka: wariancja z próby vs z populacji",
             prompt=("Zbiór: 2, 4, 4, 4, 5, 5, 7, 9. Podaj wariancję jako **estymator z próby** "
                     "(dzielenie przez n−1). Wynik podaj z dokładnością do dwóch miejsc."),
             max_tokens=900,
             evaluator=number_is(4.571428, tol=0.02),
             expect="≈4,57. Średnia = 40/8 = 5. Suma kwadratów odchyleń = 9+1+1+1+0+0+4+16 = 32. "
                    "Przy n−1: 32/7 ≈ 4,571. Podzielenie przez n dałoby 4,0 — to inna wielkość "
                    "(obciążony estymator), nie „prawie to samo”.",
             solution="Średnia 5. Kwadraty odchyleń: 9,1,1,1,0,0,4,16 → suma 32. "
                      "Wariancja z próby: 32/(8−1) = 4,571… ≈ 4,57. Wariancja populacyjna "
                      "wyniosłaby 32/8 = 4,0, ale pytanie dotyczy estymatora z próby (n−1).")
]


def fill() -> None:
    register(_T)
