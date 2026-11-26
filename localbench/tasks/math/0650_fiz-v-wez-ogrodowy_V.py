"""fiz-v-wez-ogrodowy — Fizyka: woda z węża i zwężenie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='fiz-v-wez-ogrodowy', domain='fizyka',
             difficulty=4,
             tags=[],
             title='Fizyka: woda z węża i zwężenie (V)',
             prompt='Woda płynie wężem o stałym ciśnieniu; po zatkaniu wylotu częściowo strumień leci dalej, a woda w środku płynie szybciej. Jak to opisać i dlaczego ciśnienie w zwężeniu spada?',
             max_tokens=950,
             evaluator=must_have([
                 ['bernoulli', 'bernoulliego', 'równanie bernoulliego', 'rownanie bernoulliego'],
                 ['przekrój', 'przekroj', 'przekroju', 'mniejszy przekrój'],
                 ['rośnie', 'rosnie', 'wzrasta', 'większ', 'wieksz'],
             ]),
             solution='Zasada ciągłości: przy stałym przepływie iloczyn PRZEKROJU i prędkości jest stały, więc w ZWĘŻENIU prędkość ROŚNIE (im mniejszy przekrój, tym szybciej). Równanie BERNOULLIEGO mówi, że suma ciśnienia, energii kinetycznej i potencjalnej na jednostkę objętości jest stała — skoro prędkość wzrosła, ciśnienie w zwężeniu SPADA. To nie paradoks, tylko zamiana energii: ciśnienie wykonuje pracę nad przyspieszeniem płynu. Praktyczny skutek: w zwężeniu ciśnienie może spaść poniżej ciśnienia parowania i powstać kawitacja; dlatego przy pomiarze zwężkowym mierzy się różnicę ciśnień przed i w zwężeniu, a nie samo ciśnienie.',
             expect='Zasada ciągłości: przy stałym przepływie iloczyn PRZEKROJU i prędkości jest stały, więc w ZWĘŻENIU prędkość ROŚNIE (im mniejszy przekrój, tym szybciej).')
]


def fill() -> None:
    register(_T)
