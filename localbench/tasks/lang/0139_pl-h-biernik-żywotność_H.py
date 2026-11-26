"""pl-h-biernik-żywotność — Polski: biernik a żywotność (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-h-biernik-żywotność", domain="polski", difficulty=3, tags=["edge", "statyczna"],
             title="Polski: biernik a żywotność (hard)",
             prompt=(
                 "Wyjaśnij różnicę między „widzę kot” a „widzę kota” i podaj regułę biernika dla "
                 "rzeczowników męskich."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["dopełniacz", "dopelniacz", "genitive", "forma dopełniacz"],
                 ["żywotn", "zywotn", "animat"],
                 ["widzę kota", "kota"],
                 ["mianownik", "ta sama forma", "równa mianownikowi", "równa się mianownikowi"],
             ]),
             solution=(
                 "W liczbie pojedynczej biernik rzeczowników męskich ŻYWOTNYCH (osoby, zwierzęta) "
                 "jest równy DOPEŁNIACZOWI: „widzę KOTA” (nie „kot”). Rzeczowniki męskie "
                 "nieżywotne mają biernik równy MIANOWNIKOWI: „widzę stół”. Reguła jest "
                 "skrótem: „kota” dostaje wszystko, co żywe — stąd popularne „widzę kot” jest "
                 "błędem."
             ),
             expect="Żywotne: biernik = dopełniacz (kota); nieżywotne: biernik = mianownik (stół).")
]


def fill() -> None:
    register(_T)
