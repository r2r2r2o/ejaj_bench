"""llm-liczenie-tokenow — LLM: szacowanie kosztu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="llm-liczenie-tokenow", domain="llm", difficulty=2, lang="pl", title="LLM: szacowanie kosztu",
         prompt=("Prompt ma 3200 tokenów, odpowiedź 800 tokenów. Model generuje 25 tok/s, prefill 400 tok/s. "
                 "Ile potrwa odpowiedź (bez narzutu)? Podaj wynik w sekundach z dokładnością do 0,1 s."),
         max_tokens=350,
         evaluator=has_num(40.0, 0.5, need_words=["s", "sekund", "prefill", "tok/s"]),
         expect="Prefill: 3200/400 = 8 s; decode: 800/25 = 32 s; razem 40 s.")
]


def fill() -> None:
    register(_T)
