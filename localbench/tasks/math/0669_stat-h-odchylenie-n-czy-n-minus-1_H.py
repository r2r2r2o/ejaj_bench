"""stat-h-odchylenie-n-czy-n-minus-1 — Statystyka: odchylenie z n czy z n−1 (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="stat-h-odchylenie-n-czy-n-minus-1", domain="statystyka",
             difficulty=3, tags=["edge"],
             title="Statystyka: odchylenie z n czy z n−1 (H)",
             prompt=(
                 "Z pięciu pomiarów: 2, 4, 4, 4, 6 — laborant policzył odchylenie standardowe, "
                 "dzieląc sumę kwadratów odchyleń przez 5, i dostał 1,26. Kierownik mówi, że "
                 "powinno wyjść 1,41. Kto ma rację i dlaczego obie liczby są poprawne?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["próby", "proby", "próbk", "probk"],
                 ["populacj"],
                 ["n-1", "n − 1", "n–1", "n - 1", "n−1"],
                 ["obciąż", "obciaz", "nieobciąż", "nieobciaz", "korekt"],
                 ["stopni swobody", "stopien swobody", "stopni"],
             ]),
             solution=(
                 "Obaj mają rację, bo liczą DWIE RÓŻNE rzeczy. Dzielenie przez n daje odchylenie "
                 "standardowe POPULACJI (gdy 2, 4, 4, 4, 6 to cała zbiorowość): wariancja "
                 "= (4+0+0+0+4)/5 = 1,6, a pierwiastek to 1,26. Dzielenie przez N−1 daje "
                 "odchylenie standardowe PRÓBY, czyli estymator dla większej zbiorowości: "
                 "8/4 = 2, pierwiastek 1,41. Różnica nie jest kaprysem: przy dzieleniu przez n "
                 "estymator jest OBCIĄŻONY — systematycznie zaniża wariancję populacji, bo "
                 "odchylenia liczy się od średniej z TEJ SAMEJ próby, a ta średnia zawsze leży "
                 "bliżej danych niż prawdziwa. Dzielenie przez N−1 (liczba STOPNI SWOBODY: "
                 "jedna informacja zużyta na średnią) koryguje to OBCIĄŻENIE. Praktyczna reguła: "
                 "opisujesz to, co masz — dziel przez n; wnioskujesz o czymś większym — dziel "
                 "przez n−1. Przy dużej próbie różnica znika, przy pięciu pomiarach to 12%."
             ),
             expect="Obie poprawne: /n to populacja, /(n−1) to nieobciążony estymator próby.")
]


def fill() -> None:
    register(_T)
