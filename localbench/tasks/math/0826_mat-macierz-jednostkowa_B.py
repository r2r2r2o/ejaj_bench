"""mat-macierz-jednostkowa — Macierze: macierz jednostkowa (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="mat-macierz-jednostkowa", domain="macierze", difficulty=1, lang="pl",
         title="Macierze: macierz jednostkowa (banalne)",
         prompt=("Czym jest macierz jednostkowa I₃ i ile wynosi A·I₃ dla dowolnej macierzy A o wymiarze 3×3? "
                 "Format: `A·I₃ = <odpowiedź>`."),
         max_tokens=400,
         evaluator=kw([("jednostkowa", ["jedynk", "diagonal", "przekątn", "przekatn"]),
                       ("wynik", ["ta sama macierz", "nie zmienia", "bez zmian", "równa się a", "rowna sie a",
                                  "= a", "równa a", "rowna a", "a·i", "a*i", "a razy i"])]),
         expect="I₃ ma jedynki na przekątnej i zera poza nią; A·I₃ = A (macierz nie zmienia się).")
]


def fill() -> None:
    register(_T)
