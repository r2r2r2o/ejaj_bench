"""vec-kat-cos — Wektory: cosinus kąta

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _cos(text: str) -> tuple[float, str]:
    from fractions import Fraction
    body = (text or '').replace('−', '-')
    m = re.search(r'(?i)\bcos(?:inus)?\s*=\s*([+-]?\d+)\s*/\s*(\d+)', body)
    if not m or int(m.group(2)) == 0:
        return 0.0, 'brak ułamka przypisanego do cos'
    value = Fraction(int(m.group(1)), int(m.group(2)))
    if value != Fraction(4, 9):
        return 0.0, f'błędna wartość cos: {value}'
    suffix = body[m.end():]
    approx = re.search(r'(?:≈|~|≃|\b(?:okolo|około|w przybliżeniu|w przyblizeniu)\s*)\s*([+-]?\d+[.,]\d+)', suffix, re.I)
    if approx and abs(float(approx.group(1).replace(',', '.')) - 4/9) <= .0001:
        return 1.0, 'poprawny ułamek i przybliżenie'
    return 0.5, 'poprawny ułamek, brak poprawnego przybliżenia'

_T: list[Task] = [
    Task(key="vec-kat-cos", domain="wektory", difficulty=3, lang="pl",
         title="Wektory: cosinus kąta",
         prompt=("Oblicz cosinus kąta między u = [2, −1, 2] i w = [1, 2, 2]. Podaj dokładną wartość "
                 "(ułamek) i przybliżenie. Format: `cos = <ułamek>`."),
         max_tokens=500,
         evaluator=lambda t, _=(""): _cos(t),
         expect="cos = 4/9 ≈ 0,4444 (u·w = 4, |u| = |w| = 3).")
]


def fill() -> None:
    register(_T)
