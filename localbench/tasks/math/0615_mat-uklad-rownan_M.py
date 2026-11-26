"""mat-uklad-rownan — Matematyka: układ równań

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _assigned(text: str, name: str) -> float | None:
    pattern = rf"(?<![\w]){re.escape(name)}\s*=\s*([+-]?\d+(?:[.,]\d+)?)"
    matches = list(re.finditer(pattern, text or "", re.I))
    return float(matches[-1].group(1).replace(",", ".")) if matches else None

def _system(text: str) -> tuple[float, str]:
    checks = {"x=4": _assigned(text, "x") == 4, "y=3": _assigned(text, "y") == 3}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="mat-uklad-rownan", domain="matematyka", difficulty=3, lang="pl", title="Matematyka: układ równań",
         prompt=("Rozwiąż układ: 2x + y = 11, x − y = 1. Podaj x i y. Format: `x = <liczba>, y = <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _system(t),
         expect="x = 4, y = 3.")
]


def fill() -> None:
    register(_T)
