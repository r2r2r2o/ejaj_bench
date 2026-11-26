"""llm-temperatura — LLM: temperatura i top-p

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-temperatura", domain="llm", difficulty=1, lang="pl", title="LLM: temperatura i top-p",
         prompt=("Czym różni się `temperature` od `top_p` w próbkowaniu tokenów? Kiedy ustawić temperature=0? "
                 "Maksymalnie 3 zdania."),
         max_tokens=700,
         evaluator=kw([("temperatura skaluje", ["skaluje", "logit", "rozkład", "rozkad", "ostrość", "ostrosc", "spłaszcza", "splaszcza"]),
                       ("top-p obcina", ["obcina", "ogon", "najbardziej prawdopodobn", "dystrybuant", "cumulative", "nucleus"]),
                       ("temp 0 deterministyczne", ["temperature=0", "temperature = 0", "temp 0", "temp=0",
                                                    "determinist", "greedy", "zachłann", "zachłan", "powtarzaln"])]),
         expect="Temperatura skaluje logity (dzieli przez T) i zmienia ostrość rozkładu; top-p obcina ogon do "
                "zbioru o skumulowanym prawdopodobieństwie p. temperature=0 = greedy/deterministyczne.")
]


def fill() -> None:
    register(_T)
