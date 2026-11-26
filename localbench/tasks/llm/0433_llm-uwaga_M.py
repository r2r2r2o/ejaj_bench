"""llm-uwaga — LLM: attention i złożoność

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-uwaga", domain="llm", difficulty=3, lang="pl", title="LLM: attention i złożoność",
         prompt=("Dlaczego mechanizm self-attention ma złożoność O(n²) względem długości sekwencji i co robi "
                 "FlashAttention? Jedno zdanie na każdy punkt."),
         max_tokens=450,
         evaluator=kw([("n^2", ["n²", "n^2", "kwadrat", "par", "każdy z każdym", "kazdy z kazdym", "parow"]),
                       ("pamięć", ["pamięc", "pamiec", "macierz", "attention matrix", "materializ"]),
                       ("flashattention", ["błysk", "flash", "sram", "tiling", "kafelk", "io-aware", "nie materializuje"])]),
         expect="Każdy token porównywany z każdym, więc macierz uwagi ma n² elementów (czas i pamięć). "
                "FlashAttention liczy attention w kaflach (tiling), trzymając bloki w SRAM, i nie materializuje "
                "pełnej macierzy n² w HBM.")
]


def fill() -> None:
    register(_T)
