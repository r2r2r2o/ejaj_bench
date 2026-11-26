"""logo-h-kat-zewnetrzny — Logo: figura zamknięta i suma obrotów

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-h-kat-zewnetrzny", domain="logo", difficulty=3, tags=["edge", "statyczna"],
             title="Logo: figura zamknięta i suma obrotów",
             prompt=(
                 "Program dwanaście razy wykonuje odcinek TEJ SAMEJ długości i skręt "
                 "o trzydzieści stopni W TĘ SAMĄ stronę. Opisz, co powstanie, i uzasadnij, "
                 "dlaczego kontur się domyka — oraz czy do domknięcia wystarczą same "
                 "skręty i jaką rolę gra równość boków."
             ),
             max_tokens=500,
             # F0456: sama suma 360° gwarantuje tylko powrót KIERUNKU; domknięcie
             # POZYCJI wymaga równych boków (wektory przeciwne się znoszą).
             evaluator=must_have([
                 ["dwunastokąt", "dwunastobok", "12 boków"],
                 ["360", "pełny obrót"],
                 ["wraca do punktu", "punkt startu", "punktu startu", "zamkni"],
                 ["kąt zewnętrzny", "skręt", "obrót o"],
                 ["powrót kierunku", "powrot kierunku", "ten sam kierunek",
                  "kierunek wraca", "sama suma", "samo 360", "nie wystarcza",
                  "nie wystarczy", "suma wektorów", "suma wektorow",
                  "przy jednym dłuższym", "przy jednym dluzszym",
                  "nierówne boki", "nierowne boki", "gdyby boki"],
             ]),
             solution=(
                 "Powstanie dwunastokąt foremny — 12 boków TEJ SAMEJ długości ze skrętami "
                 "w tę samą stronę. SAMA SUMA skrętów 360° gwarantuje tylko POWRÓT KIERUNKU "
                 "(żółw patrzy jak na starcie), a domknięcie pozycji — powrót do punktu "
                 "startu — wymaga jeszcze równych boków: przy jednym dłuższym boku kierunek "
                 "by wrócił, a kontur by się nie zamknął (suma wektorów byłaby niezerowa). "
                 "Kąt skrętu 30° jest tu kątem zewnętrznym wielokąta (180 minus kąt "
                 "wewnętrzny 150°) — pomylenie tych dwóch daje spiralę zamiast figury."
             ),
             expect="Dwunastokąt foremny; 360° zwraca kierunek, równe boki domykają pozycję.")
]


def fill() -> None:
    register(_T)
