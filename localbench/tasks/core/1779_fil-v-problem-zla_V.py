"""fil-v-problem-zla — Teologia filozoficzna: problem zła

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fil-v-problem-zla", domain="filozofia", difficulty=4,
             title="Teologia filozoficzna: problem zła",
             prompt=("Sformułuj logiczny problem zła. Czy same zdania o wszechmocy, "
                     "wszechdobroci i istnieniu zła tworzą sprzeczność? Podaj potrzebne "
                     "dodatkowe przesłanki i możliwą odpowiedź na ten argument."),
             max_tokens=600,
             evaluator=must_have([["nie są formalnie sprzeczne", "nie sa formalnie sprzeczne", "same nie są sprzeczne", "same nie sa sprzeczne"],
                                  ["usun", "zapob", "elimin"],
                                  ["wszechmoc", "wszechdobr"],
                                  ["teodyce", "większ", "wieksz", "powód", "powod"]]),
             solution="Same trzy twierdzenia nie są formalnie sprzeczne. Potrzebna jest dodatkowa PRZESŁANKA, że wszechmocny i wszechdobry byt wie o złu i może oraz chce mu ZAPOBIEC, bez nadrzędnego powodu, by je dopuścić. TEODYCEA może kwestionować tę przesłankę, wskazując np. na większe dobro; nie rozstrzyga to automatycznie sporu.",
             expect="Sprzeczność wymaga dodatkowych przesłanek o wiedzy, mocy i chęci zapobiegania złu; możliwa teodycea.")
]


def fill() -> None:
    register(_T)
