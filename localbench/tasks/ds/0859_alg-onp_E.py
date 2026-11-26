"""alg-onp — Algorytmy: notacja odwrotna (ONP)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _rpn(text: str) -> tuple[float, str]:
    """Dwa oznaczone wyniki ONP, z porównaniem liczb zamiast podciągów."""
    import re
    labels = list(re.finditer(r'(?<![\d.])([12])\s*\)\s*([+-]?\d+(?:[.,]\d+)?)', text or ''))
    answers = {}
    for m in labels:
        answers.setdefault(m.group(1), []).append(float(m.group(2).replace(',', '.')))
    ok1 = len(answers.get('1', [])) == 1 and answers['1'][0] == 35
    ok2 = len(answers.get('2', [])) == 1 and answers['2'][0] == 6
    return (1.0 if ok1 and ok2 else 0.0), f"1→35={ok1} | 2→6={ok2}"

_T: list[Task] = [
    Task(key="alg-onp", domain="algorytmy", difficulty=2, lang="pl",
         title="Algorytmy: notacja odwrotna (ONP)",
         prompt=("Oblicz wyrażenia w ONP: (1) `3 4 + 5 *`, (2) `6 2 / 3 +`. Format: `1) X, 2) Y`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _rpn(t),
         expect="1) 35, 2) 6 ((3+4)·5; 6/2+3).")
]


def fill() -> None:
    register(_T)
