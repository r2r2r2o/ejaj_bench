"""pl-h-liczba-mnoga — Polski: liczba mnoga rzeczowników męskich (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-h-liczba-mnoga", domain="polski", difficulty=3, tags=["edge", "statyczna"],
             title="Polski: liczba mnoga rzeczowników męskich (hard)",
             prompt=(
                 'Dlaczego przy rzeczownikach oznaczających osoby mówimy inaczej niż przy nazwach przedmiotów? Wyjaśnij regułę dla mianownika liczby mnogiej rodzaju męskiego.'
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['męskoosobow', 'meskoosobow', 'personal'],
                 ['męskonieżywotn', 'meskoniezywotn', 'męskorzeczow', 'meskorzeczow'],
                 ['ci studenci', 'ci studenci', 'zaimek ci'],
                 ['te stoły', 'te komputery', 'zaimek te'],
             ]),
             solution=(
                 "W mianowniku liczby mnogiej rodzaj męski dzieli się na MĘSKOOSOBOWY i "
                 "NIEmęskoosobowy (męskorzeczowy). Męskoosobowe (ludzie) biorą zaimek `ci` i "
                 "końcówki osobowe: „CI STUDENCI”, „ci lekarze”. Rzeczowniki męskonieżywotnie "
                 "biorą `te`: „TE stoły”, „te komputery”. Wybór zależy więc od tego, czy "
                 "oznaczamy osoby, a nie od brzmienia."
             ),
             expect="Męskoosobowe → ci (studenci), męskonieżywotnie → te (stoły).")
]


def fill() -> None:
    register(_T)
