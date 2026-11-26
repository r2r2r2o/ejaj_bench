"""rx-lookahead-json — Pułapka: regex a JSON

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw
import json

_T: list[Task] = [
    Task(key="rx-lookahead-json", domain="regex", difficulty=3, lang="pl", title="Pułapka: regex a JSON",
         prompt=("Dlaczego parsowanie JSON-a wyrażeniem regularnym jest złym pomysłem? Podaj dwa konkretne "
                 "przypadki, w których regex zawodzi, i jedno poprawne podejście."),
         max_tokens=1000,
         evaluator=kw([("zagnieżdżenie", ["zagnieżdż", "zagniezdz", "nested", "poziom", "rekuren"]),
                       ("napisy/cytaty", ["cudzysł", "cudzysl", "string", "escape", "znak w znaku", "\\\"", "wewnątrz napisu"]),
                       ("poprawne podejście", ["json.loads", "parser", "parsow", "json library", "bibliotek", "deserializ"])]),
         expect="Regex nie obsługuje rekurencyjnych struktur (dowolne zagnieżdżenie) ani poprawnie napisów "
                "z escapowanymi cudzysłowami/klamerami w środku. Poprawnie: prawdziwy parser (`json.loads`).")
]


def fill() -> None:
    register(_T)
