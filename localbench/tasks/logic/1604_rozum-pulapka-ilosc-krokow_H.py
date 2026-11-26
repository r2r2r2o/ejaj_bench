"""rozum-pulapka-ilosc-krokow — Rozumowanie: ile cięć trzeba naprawdę (trudne)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="rozum-pulapka-ilosc-krokow", domain="rozumowanie", difficulty=3,
             title="Rozumowanie: ile cięć trzeba naprawdę (trudne)",
             prompt=("Mamy prostokątny tort. Ile cięć nożem (proste cięcia, każdy przez cały blok) "
                     "trzeba, aby otrzymać dokładnie 8 równych kawałków? Podaj minimalną liczbę "
                     "cięć i wyjaśnij, dlaczego naiwna odpowiedź „7” jest błędna."),
             max_tokens=400,
             # prompt: „wyjaśnij, dlaczego naiwna odpowiedź 7 jest błędna”
             evaluator=number_is(3.0, tol=0.01, min_uzasadnienie=6),
             expect="3 cięcia: jedno przez środek wzdłuż, jedno w poprzek, jedno poziomo "
                    "(1 → 2 → 4 → 8 kawałków). Odpowiedź 7 to liczenie „n kawałków = n−1 cięć”, "
                    "które działa tylko przy cięciu po kolei jednego kawałka, a nie całego bloku.",
             solution="3 cięcia: przez środek wzdłuż, w poprzek i poziomo. W tym konkretnym "
                      "układzie wzajemnie prostopadłe płaszczyzny przecinają dotychczasowe "
                      "kawałki na połowy: 1→2→4→8 równych części. Dwa proste cięcia dają "
                      "najwyżej cztery części, więc trzy są minimalne. Siedem nie jest konieczne: "
                      "jedno cięcie może dzielić kilka kawałków. Nie każde cięcie przez cały "
                      "blok podwaja liczbę części.")
]


def fill() -> None:
    register(_T)
