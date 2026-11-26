"""vec-h-rownoleglosc — Wektory: warunek równoległości (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.vector_review import vector_review

_T: list[Task] = [
    Task(key="vec-h-rownoleglosc", domain="wektory", difficulty=3, tags=["edge", "statyczna"],
             title="Wektory: warunek równoległości (hard)",
             prompt=(
                 "Dane są wektory u = (2, −3, 1) i v = (−4, 6, k).\n"
                 "a) Dla jakiego k są równoległe (współliniowe)?\n"
                 "b) Jak to sprawdzić iloczynem wektorowym?\n"
                 "c) Czy przy tym k są zgodnie, czy przeciwnie skierowane?"
             ),
             max_tokens=1000,
             evaluator=vector_review(must_have([
                 ["-2", "−2", "k = -2", "k=-2"],
                 ["iloczyn wektorow", "cross", "zero", "zerow"],
                 ["przeciwn", "−", "-", "odwrotn"],
                 ["dwa razy", "dwukrotn", "drugi jest", "2 razy"],
             ]), 'orientation'),
             solution=(
                 'a) v musi być wielokrotnością u: v = t·u. Z pierwszej współrzędnej '
                 '−4 = 2t → t = −2. Sprawdzamy drugą: 6 = −2·(−3) = 6 ✓. Trzecia: '
                 'k = −2·1 = −2. Zatem k = −2.\n'
                 'b) Równoległość ⇔ iloczyn wektorowy u × v = (0,0,0). Tu u × v da wektor '
                 'zerowy dla k = −2 (i tylko wtedy).\n'
                 'c) t = −2 < 0, więc wektory są PRZECIWNIE skierowane (zwroty przeciwne), '
                 'a v jest dwa razy dłuższy od u.'
             ),
             expect="k = −2; u × v = 0; t < 0 → przeciwnie skierowane.")
]


def fill() -> None:
    register(_T)
