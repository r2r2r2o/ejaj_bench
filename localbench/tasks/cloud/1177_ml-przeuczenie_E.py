"""ml-przeuczenie — ML: przeuczenie i jak je rozpoznać

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ml-przeuczenie", domain="ml", difficulty=2, tags=STATIC,
             title="ML: przeuczenie i jak je rozpoznać",
             prompt=("Co to jest przeuczenie (overfitting)? Jak je rozpoznać po metrykach i jak "
                     "mu zapobiec?"),
             max_tokens=900,
             evaluator=must_have([["trening", "train"], ["walidac", "test", "walidacyj"],
                                  ["regularyzac", "dropout", "wczesn", "augmentac",
                                   "wiecej danych"]]),
             expect="Model uczy się szumu z treningu: błąd treningowy bardzo niski, walidacyjny "
                    "wysoki. Zapobieganie: regularyzacja (L1/L2, dropout), wcześniejsze "
                    "zatrzymanie, augmentacja, więcej danych, prostszy model.")
]


def fill() -> None:
    register(_T)
