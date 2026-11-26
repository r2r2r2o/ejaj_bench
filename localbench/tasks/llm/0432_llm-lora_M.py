"""llm-lora — LLM: LoRA i QLoRA

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-lora", domain="llm", difficulty=3, lang="pl", title="LLM: LoRA i QLoRA",
         prompt=("Czym jest LoRA i czym różni się od pełnego fine-tuningu? Co dodatkowo robi QLoRA? "
                 "Podaj dwie liczby: typowy rangi `r` i redukcję liczby trenowanych parametrów."),
         max_tokens=500,
         evaluator=kw([("niskorzędowe", ["niskorzęd", "niskorzed", "low-rank", "rangi", "ranga", "A i B", "AB"]),
                       ("zamrożone wagi", ["zamraż", "zamraz", "nie zmienia", "freeze", "bazow"]),
                       ("qlora kwantyzuje", ["4 bit", "4-bit", "kwantyz", "nf4", "quantiz"]),
                       ("ranga", ["8", "16", "32", "r=8", "r=16"]),
                       ("redukcja", ["1%", "0.1%", "0,1%", "mniej niż", "mniej niz", "procent"])]),
         expect="LoRA dodaje niskorzędowe macierze A i B do wybranych warstw i trenuje tylko je, zostawiając "
                "bazowe wagi zamrożone. QLoRA dodatkowo kwantyzuje bazę do 4 bitów (NF4) i trenuje adaptery "
                "w wyższej precyzji. Typowo r=8..16, trenuje się <1% parametrów.")
]


def fill() -> None:
    register(_T)
