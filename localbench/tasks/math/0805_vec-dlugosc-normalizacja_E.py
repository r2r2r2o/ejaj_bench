"""vec-dlugosc-normalizacja — Wektory: długość i wektor jednostkowy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _has_numbers(text: str, values: list[float]) -> bool:
    from localbench.util import numbers

    found = numbers(text or "")
    return all(any(abs(f - v) <= 2e-3 * max(1.0, abs(v)) for f in found) for v in values)

def _norm_vec(text: str) -> tuple[float, str]:
    import re

    from localbench.tasks._internal.ext import seq as _seq

    if not re.search(r"długo|dlugo|norma|\|v\||\|\s*v\s*\|", text or "", re.I):
        return 0.0, "brak długości wektora w odpowiedzi"
    ok_len = _has_numbers(text, [5])
    s_vec, _ = _seq([[0.6, 0.8]], tol=2e-3)(text)
    return round(0.5 * ok_len + 0.5 * s_vec, 2), f"|v|={'ok' if ok_len else 'NIE'} | v̂={s_vec:.2f}"

_T: list[Task] = [
    Task(key="vec-dlugosc-normalizacja", domain="wektory", difficulty=2, lang="pl",
         title="Wektory: długość i wektor jednostkowy",
         prompt=("Dla wektora v = [3, 4] podaj jego długość i znormalizowany wektor jednostkowy. "
                 "Format: `|v| = <liczba>, v̂ = [x, y]`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _norm_vec(t),
         expect="|v| = 5, v̂ = [0,6, 0,8].")
]


def fill() -> None:
    register(_T)
