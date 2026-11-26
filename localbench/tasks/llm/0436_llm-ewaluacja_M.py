"""llm-ewaluacja — LLM: benchmarki i ich pułapki

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-ewaluacja", domain="llm", difficulty=3, lang="pl", title="LLM: benchmarki i ich pułapki",
         prompt=("Dlaczego wyniki benchmarków LLM bywają zawyżone? Wymień 3 zjawiska (po jednym zdaniu każde) "
                 "i podaj, jak temu przeciwdziałać w domowym benchmarku."),
         max_tokens=500,
         evaluator=kw([("kontaminacja", ["kontaminac", "wyciek", "leak", "train", "treningu", "dane testowe"]),
                       ("overfit do formatu", ["overfit", "przeucz", "format", "prompt engineering", "few-shot"]),
                       ("dobór/zakres", ["dobór", "dobor", "selekcj", "cherry", "wybór", "wybor", "variance", "wariancj", "mała próba", "mala proba"]),
                       ("przeciwdziałanie", ["izolac", "śwież", "swiez", "nowe zadania", "prywatn", "held-out", "powtarzaj", "seed", "determinist"])]),
         expect="(1) Kontaminacja: zadania testowe były w danych treningowych; (2) overfitting do formatu promptu/"
                "few-shotów; (3) cherry-picking i wariancja przy małej próbie. Przeciwdziałanie: świeże/izolowane "
                "zadania, powtarzalne seeds i temperature 0, raportowanie wszystkich wyników, a nie najlepszych.")
]


def fill() -> None:
    register(_T)
