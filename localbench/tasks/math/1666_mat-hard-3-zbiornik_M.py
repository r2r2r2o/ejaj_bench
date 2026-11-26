"""mat-hard-3-zbiornik — Matematyka: napełnianie i opróżnianie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-hard-3-zbiornik", domain="matematyka", difficulty=3,
             title="Matematyka: napełnianie i opróżnianie",
             prompt=("Pierwszy kran napełnia zbiornik w 5 h, drugi w 15 h, odpływ opróżnia go "
                     "w 10 h. Wszystkie trzy otwarte jednocześnie — po ilu godzinach zbiornik "
                     "się napełni? Pamiętaj, że strumienie się sumują (odpływ działa przeciwnie). "
                     "Podaj liczbę godzin."),
             max_tokens=700,
             evaluator=number_is(6.0, tol=0.02),
             expect="6 godzin. Wydajność netto: 1/5 + 1/15 − 1/10 = 6/30 + 2/30 − 3/30 = 5/30 "
                    "= 1/6 zbiornika na godzinę, więc pełny zbiornik to 6 h. Wynik 6 NIE "
                    "występuje w treści — trzeba go policzyć. Pułapka: pominięcie odpływu daje "
                    "3,75 h (1/5 + 1/15 = 4/15).",
             solution="Wydajności: kran 1 = 1/5, kran 2 = 1/15, odpływ = −1/10 (na godzinę). "
                      "Suma: 6/30 + 2/30 − 3/30 = 5/30 = 1/6 zbiornika na godzinę. "
                      "Pełny zbiornik: 6 godzin.")
]


def fill() -> None:
    register(_T)
