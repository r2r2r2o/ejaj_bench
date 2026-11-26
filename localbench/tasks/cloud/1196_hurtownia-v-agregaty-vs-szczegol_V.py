"""hurtownia-v-agregaty-vs-szczegol — Hurtownia: agregat i szczegół się nie zgadzają (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-v-agregaty-vs-szczegol", domain="hurtownia", difficulty=4, tags=["statyczna"],
             title="Hurtownia: agregat i szczegół się nie zgadzają (very hard)",
             prompt=(
                 "Raport z tabeli agregatów pokazuje inną sumę niż raport z tabeli faktów. "
                 "Podaj możliwe przyczyny i jak ustalić, która liczba jest prawdziwa."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["śwież", "swiez", "opóźnien", "opoznien", "lag", "nie zdążył", "nie zdazyl", "wieczor"],
                 ["filtr", "warunek", "where", "zakres"],
                 ["duplikat", "podwójn", "podwojn", "zdublow", "join"],
                 ["rekalkulacj", "przelicz", "odśwież", "odswiez", "refresh"],
                 ["źródł", "zrodl", "fact", "szczegół", "szczegol"],
             ]),
             solution=(
                 "Najczęstsze przyczyny: agregat nie został ODŚWIEŻONY po nowym ładunku (świeżość), "
                 "raport szczegółowy ma inny FILTR (np. inne zakresy dat), join do wymiarów "
                 "zdublował wiersze, albo agregat liczono z innej definicji/źródła. Rozstrzygnięcie: "
                 "liczyć od szczegółu, sprawdzić datę odświeżenia agregatu i porównać sumy po "
                 "każdym wcięciu (dzień, kategoria), żeby zlokalizować rozjazd. Naprawa to "
                 "rekalkulacja agregatu z tabeli faktów."
             ),
             expect="Świeżość, filtr, duplikaty joinów; prawda = szczegół, potem rekalkulacja.")
]


def fill() -> None:
    register(_T)
