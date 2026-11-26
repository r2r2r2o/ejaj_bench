"""log-bitowe-maska — Logika bitowa: maski i przesunięcia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _bitops(text: str) -> tuple[float, str]:
    want = {"and": 2, "or": 15, "xor": 13, "shl": 22}
    hits, notes = 0, []
    for label, value in want.items():
        matches = list(re.finditer(rf"(?<![\w]){label}\s*[:=]\s*([+-]?\d+)(?![\d]|[.,]\d)", text or "", re.I))
        ok = bool(matches and int(matches[-1].group(1)) == value)
        hits += ok
        notes.append(f"{label}={'ok' if ok else 'NIE'}")
    return hits / 4, " | ".join(notes)

_T: list[Task] = [
    Task(key="log-bitowe-maska", domain="logika", difficulty=2, lang="pl",
         title="Logika bitowa: maski i przesunięcia",
         prompt=("Dla x = 0b1011 (11) podaj wyniki: x & 0b0110, x | 0b0110, x ^ 0b0110, x << 1. "
                 "Format: `and: A, or: B, xor: C, shl: D` (liczby dziesiętne)."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _bitops(t),
         expect="and: 2, or: 15, xor: 13, shl: 22.")
]


def fill() -> None:
    register(_T)
