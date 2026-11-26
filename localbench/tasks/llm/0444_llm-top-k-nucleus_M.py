"""llm-top-k-nucleus — LLM: top-k vs nucleus

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-top-k-nucleus", domain="llm", difficulty=3, lang="pl", title="LLM: top-k vs nucleus",
         prompt=("Model ma rozkład: A=0.5, B=0.3, C=0.15, D=0.05. Dla top_p=0.85 wskaż zbiór tokenów "
                 "dopuszczonych do próbkowania (najmniejszy prefiks) i uzasadnij jednym zdaniem. "
                 "Format: `Zbiór: A, B, ...`."),
         max_tokens=350,
         evaluator=kw([("zbiór", ["a, b, c", "a,b,c", "ab c"]), ("uzasadnienie", ["0.95", "0,95", "0.8", "0,8", "kumulac", "suma"])]),
         expect="Zbiór: A, B, C — skumulowane prawdopodobieństwo A+B = 0.8 < 0.85, więc trzeba dodać C (0.95 ≥ 0.85). "
                "D to już ogon odcięty przez nucleus.")
]


def fill() -> None:
    register(_T)
