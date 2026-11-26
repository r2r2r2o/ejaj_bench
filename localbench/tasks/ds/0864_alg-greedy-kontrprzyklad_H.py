"""alg-greedy-kontrprzyklad — Pułapka: algorytm zachłanny nie jest optymalny

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _greedy(text: str) -> tuple[float, str]:
    import re

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    greedy = re.search(r"zach[łl]ann\w*\s*[:=]?\s*3\b", body, re.I)
    opt = re.search(r"optymaln\w*\s*[:=]?\s*2\b", body, re.I)
    if greedy and opt:
        return 1.0, "poprawnie: zachłanny 3 monety, optymalnie 2"
    if re.search(r"zach[łl]ann\w*\s*[:=]?\s*2\b", body, re.I):
        return 0.0, "błędnie: zachłanny wydaje 4+1+1, czyli 3 monety"
    return 0.0, "oczekiwano: zachłanny 3, optymalny 2"

_T: list[Task] = [
    Task(key="alg-greedy-kontrprzyklad", domain="algorytmy", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: algorytm zachłanny nie jest optymalny",
         prompt=("Wydajemy 6 jednostek monetami {1, 3, 4}. Ile monet da algorytm zachłanny (największe "
                 "najpierw), a ile wynosi rozwiązanie optymalne? Format: `zachłanny: X, optymalny: Y`."),
         max_tokens=500,
         evaluator=lambda t, _=(""): _greedy(t),
         expect="zachłanny: 3 (4+1+1), optymalny: 2 (3+3) — zachłanny nie jest optymalny dla tego zbioru.")
]


def fill() -> None:
    register(_T)
