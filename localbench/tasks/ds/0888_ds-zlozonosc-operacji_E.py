"""ds-zlozonosc-operacji — Struktury: złożoności operacji

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _ds_complexity(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    checks = [
        ("hash O(1)", r"(a)[^\n;]{0,40}(o\(1\)|stał|stal|constant)"),
        ("kopiec O(log n)", r"(b)[^\n;]{0,40}(log)"),
        ("BST O(n)", r"(c)[^\n;]{0,40}o\(n\)"),
    ]
    hits, notes = 0, []
    for label, pat in checks:
        ok = bool(re.search(pat, low))
        hits += ok
        notes.append(f"{label}={'ok' if ok else 'NIE'}")
    return hits / 3, " | ".join(notes)

_T: list[Task] = [
    Task(key="ds-zlozonosc-operacji", domain="struktury_danych", difficulty=2, lang="pl",
         title="Struktury: złożoności operacji",
         prompt=("Podaj złożoność: (a) średnią dla wyszukiwania w dobrej tablicy mieszającej, "
                 "(b) wstawianie do kopca w najgorszym przypadku, (c) wyszukiwanie w niezrównoważonym BST w najgorszym przypadku. "
                 "Format: `a: O(...), b: O(...), c: O(...)`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _ds_complexity(t),
         expect="a: O(1), b: O(log n), c: O(n) — hash średnio stały czas, kopiec logarytmiczny, "
                "niezrównoważone BST degeneruje się do listy.")
]


def fill() -> None:
    register(_T)
