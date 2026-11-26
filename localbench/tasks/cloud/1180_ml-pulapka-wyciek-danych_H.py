"""ml-pulapka-wyciek-danych — Pułapka ML: wyciek danych

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ml-pulapka-wyciek-danych", domain="ml", difficulty=3, tags=STATIC + ["edge"],
             title="Pułapka ML: wyciek danych",
             prompt=("Model ma 99% trafności na walidacji, a na produkcji 60%. Podaj dwie "
                     "najbardziej prawdopodobne przyczyny związane z danymi."),
             max_tokens=400,
             evaluator=must_have([["wyciek", "leak"], ["trening", "train"],
                                  ["cecha", "feature", "przyszlosc", "target"]]),
             expect="1) Wyciek danych: w cechach znalazła się informacja z celu lub z przyszłości "
                    "(np. pole wypełniane po zdarzeniu). 2) Przesunięcie rozkładu: dane "
                    "produkcyjne różnią się od treningowych (drift), albo walidacja nie była "
                    "odseparowana czasowo.")
]


def fill() -> None:
    register(_T)
