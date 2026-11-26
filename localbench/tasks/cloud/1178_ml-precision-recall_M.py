"""ml-precision-recall — ML: precyzja vs czułość

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ml-precision-recall", domain="ml", difficulty=3, tags=STATIC,
             title="ML: precyzja vs czułość",
             prompt=("Czym różni się precyzja od czułości (recall)? Podaj przykład zadania, gdzie "
                     "ważniejsza jest czułość, i takie, gdzie precyzja."),
             max_tokens=350,
             evaluator=must_have([["precyzj", "precision"], ["czulosc", "recall"],
                                  ["falszywie dodatni", "false positive", "falszywie ujemny",
                                   "false negative", "fp", "fn"]]),
             expect="Precyzja = TP/(TP+FP) (jak wiele ze zgłoszonych to prawda), czułość = "
                    "TP/(TP+FN) (jak wiele z prawdziwych wykryto). Czułość ważna w diagnostyce "
                    "(nie przeoczyć choroby), precyzja w filtrach spamu (nie wyrzucać ważnych "
                    "maili).")
]


def fill() -> None:
    register(_T)
