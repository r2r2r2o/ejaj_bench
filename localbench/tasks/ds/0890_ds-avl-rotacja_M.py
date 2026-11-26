"""ds-avl-rotacja — Struktury: rotacja AVL

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _avl(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    root_ok = bool(re.search(r"korze[ńn]\w*\s*[:=]?\s*20\b", low)) or bool(re.search(r"\b20\b", low))
    rot_ok = ("prawo" in low or "right" in low or "ll" in low or "w prawo" in low) and \
             not re.search(r"lew\w*\s+rotacj", low)
    score = 0.5 * root_ok + 0.5 * rot_ok
    return round(score, 2), f"korzeń=20 {'ok' if root_ok else 'NIE'} | rotacja w prawo {'ok' if rot_ok else 'NIE'}"

_T: list[Task] = [
    Task(key="ds-avl-rotacja", domain="struktury_danych", difficulty=3, lang="pl",
         title="Struktury: rotacja AVL",
         prompt=("Do pustego drzewa AVL wstawiasz 30, 20, 10. Jaką wartość ma korzeń po rebalansowaniu "
                 "i jaka rotacja została wykonana? Format: `Korzeń: X, rotacja: <nazwa>`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _avl(t),
         expect="Korzeń: 20, rotacja: w prawo (LL) — niezbalansowanie po lewej stronie lewego poddrzewa.")
]


def fill() -> None:
    register(_T)
