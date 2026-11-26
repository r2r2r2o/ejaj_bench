"""alg-dijkstra-wynik — Algorytmy: Dijkstra — wynik

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _dijkstra(text: str) -> tuple[float, str]:
    import re

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    want = {"a": 0, "b": 3, "c": 1, "d": 4, "e": 7}
    hits, notes = 0, []
    for node, value in want.items():
        m = re.search(rf"\b{node}\b\s*[:=]\s*(-?\d+(?:[.,]\d+)?)", body, re.I)
        ok = bool(m) and abs(float(m.group(1).replace(",", ".")) - value) < 1e-9
        hits += ok
        notes.append(f"{node.upper()}={value} {'ok' if ok else 'NIE'}")
    return round(hits / 5, 2), " | ".join(notes)

_T: list[Task] = [
    Task(key="alg-dijkstra-wynik", domain="algorytmy", difficulty=3, lang="pl",
         title="Algorytmy: Dijkstra — wynik",
         prompt=("Graf: A→B (4), A→C (1), C→B (2), C→D (5), B→D (1), D→E (3). Podaj najkrótsze odległości "
                 "z A do wszystkich wierzchołków. Format: `A: 0, B: X, C: Y, D: Z, E: W`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _dijkstra(t),
         expect="A: 0, B: 3, C: 1, D: 4, E: 7 (A→C→B = 3, A→C→B→D = 4, +D→E = 7).")
]


def fill() -> None:
    register(_T)
