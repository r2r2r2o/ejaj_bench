"""alg-master-theorem — Algorytmy: rekurencja T(n) = 2T(n/2) + n

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _master(text: str) -> tuple[float, str]:
    low = (text or "").lower().replace(" ", "")
    low = low.replace("·", "*").replace("⋅", "*").replace("×", "*")
    if "nlogn" in low or "n*log" in low or "nlog" in low:
        return 1.0, "poprawnie O(n log n)"
    if "n^2" in low or "n²" in low or "o(n2)" in low:
        return 0.0, "błędnie: to nie O(n²)"
    if "o(n)" in low or "liniow" in low:
        return 0.3, "niepełnie: sam poziom nie daje O(n)"
    return 0.0, "oczekiwano O(n log n)"

_T: list[Task] = [
    Task(key="alg-master-theorem", domain="algorytmy", difficulty=3, lang="pl",
         title="Algorytmy: rekurencja T(n) = 2T(n/2) + n",
         prompt=("Rozwiąż rekurencję T(n) = 2·T(n/2) + n (T(1) = 1). Podaj klasę złożoności. "
                 "Format: `T(n) = O(...)`."),
         max_tokens=700,
         evaluator=lambda t, _=(""): _master(t),
         expect="T(n) = O(n log n) — na każdym z log n poziomów suma pracy wynosi n.")
]


def fill() -> None:
    register(_T)
