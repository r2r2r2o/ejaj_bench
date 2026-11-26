"""llm-embeddingi — LLM: embeddingi i podobieństwo

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-embeddingi", domain="llm", difficulty=2, lang="pl", title="LLM: embeddingi i podobieństwo",
         prompt=("Do czego służą embeddingi i dlaczego cosine similarity, a nie odległość euklidesowa? "
                 "Podaj wzór na cosine (w tekście)."),
         max_tokens=550,
         evaluator=kw([("embedding", ["embedding", "wektor", "reprezentacj", "semantyczn"]),
                       ("cosine", ["cosine", "kosinus", "kąt", "kat", "unormow", "norm"]),
                       ("wzór", ["dot", "iloczyn skalarny", "iloczyn", "||a||", "|a|", "norm", "(a·b)", "a*b"])]),
         expect="Embeddingi to wektory reprezentujące znaczenie tekstu; podobieństwo semantyczne mierzy się "
                "cosine, bo kierunek wektora niesie znaczenie, a długość bywa artefaktem (cosine jest "
                "niewrażliwe na skalę). cos(a,b) = (a·b) / (||a||·||b||).")
]


def fill() -> None:
    register(_T)
