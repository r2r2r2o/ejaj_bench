"""ml-walidacja-krzyzowa — ML: walidacja krzyżowa

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="ml-walidacja-krzyzowa", domain="ml", difficulty=3, tags=STATIC,
             title="ML: walidacja krzyżowa",
             prompt=("Wyjaśnij k-krotną walidację krzyżową. Dlaczego nie dzielić danych "
                     "losowo w szeregach czasowych?"),
             max_tokens=900,
             evaluator=must_have([["k-krot", "kfold", "k-fold", "krotn", "k-krotnej", "k-krotna"],
                                  ["szereg", "czas", "time"],
                                  ["przyszlo", "wyciek", "leak", "chronolog"]]),
             expect="k-krotna walidacja krzyżowa (k-fold): dane dzieli się na k części; model "
                    "trenowany na k-1 i testowany na pozostałej, wyniki uśredniane. "
                    "W szeregach czasowych losowy podział "
                    "powoduje wyciek informacji z przyszłości — trzeba dzielić chronologicznie "
                    "(walk-forward).")
]


def fill() -> None:
    register(_T)
