"""vec-wymiar-przestrzeni — Wektory: liniowa niezależność

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _indep(text: str) -> tuple[float, str]:
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    det = re.search(r'\b(?:det|wyznacznik)\s*(?:=|wynosi|to)\s*([+-]?\d+(?:[.,]\d+)?)', body)
    ok_det = bool(det and float(det.group(1).replace(',', '.')) == 1)
    explicit_no = re.search(r'\b(?:niezalezn\w*\s*:\s*nie|nie\s+(?:sa|jest)\s+(?:liniowo\s+)?niezalezn\w*)', body)
    yes = re.search(r'\bniezalezn\w*\s*:\s*tak\b|\btak\b|\b(?:sa|jest)\s+(?:liniowo\s+)?niezalezn\w*', body)
    ok_yes = bool(yes and not explicit_no)
    return (1.0 if ok_det and ok_yes else 0.0), f"det=1 {ok_det} | niezależne {ok_yes}"

_T: list[Task] = [
    Task(key="vec-wymiar-przestrzeni", domain="wektory", difficulty=2, lang="pl",
         title="Wektory: liniowa niezależność",
         prompt=("Czy wektory [1, 2, 3], [0, 1, 4] i [5, 6, 0] są liniowo niezależne? Podaj wyznacznik "
                 "macierzy z tych wektorów i odpowiedź tak/nie. Format: `det = X, niezależne: tak/nie`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _indep(t),
         expect="det = 1 (≠ 0), więc tak — wektory są liniowo niezależne.")
]


def fill() -> None:
    register(_T)
