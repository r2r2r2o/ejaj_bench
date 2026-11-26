"""alg-binary-search-porownania — Algorytmy: ile porównań w wyszukiwaniu binarnym

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="alg-binary-search-porownania", domain="algorytmy", difficulty=2, lang="pl",
         title="Algorytmy: ile porównań w wyszukiwaniu binarnym",
         prompt=("Ile maksymalnie porównań wykona wyszukiwanie binarne w posortowanej tablicy 1000 elementów? "
                 "Format: `Porównania: <liczba>`."),
         max_tokens=250,
         evaluator=has_num(10, 1e-9, ["log", "porówna", "porowna"]),
         expect="Porównania: 10 — log₂(1000) ≈ 9,97, więc trzeba 10 kroków.")
]


def fill() -> None:
    register(_T)
