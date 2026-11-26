"""alg-notacja-o — Algorytmy: notacja O — sortowania

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _big_o(text: str) -> tuple[float, str]:
    """Przypisuje każdą klasę do etykiety, zamiast szukać liter w słowach."""
    import re
    matches = re.findall(r'(?i)(?<!\w)([abc])\s*(?:\([^()]*\))?\s*[:=]\s*o\s*\(\s*([^()]*)\s*\)', text or '')
    labels = {}
    for key, expr in matches:
        norm = re.sub(r'\s+', '', expr.lower()).replace('·', '*').replace('⋅', '*').replace('×', '*').replace('{', '').replace('}', '')
        labels.setdefault(key.lower(), []).append(norm)
    accepted = {'a': {'n²', 'n^2', 'n**2'}, 'b': {'nlogn', 'n*logn', 'nlog₂n', 'n*log₂n', 'nlog2n', 'n*log2n'}, 'c': {'n'}}
    ok = {k: len(labels.get(k, [])) == 1 and labels[k][0] in allowed for k, allowed in accepted.items()}
    return (1.0 if all(ok.values()) else 0.0), f"a={ok['a']} | b={ok['b']} | c={ok['c']}"

_T: list[Task] = [
    Task(key="alg-notacja-o", domain="algorytmy", difficulty=2, lang="pl",
         title="Algorytmy: notacja O — sortowania",
         prompt=("Podaj złożoność średnią: (a) sortowanie bąbelkowe, (b) sortowanie przez scalanie, "
                 "(c) wyszukiwanie w tablicy nieposortowanej. Format: `a: O(...), b: O(...), c: O(...)`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _big_o(t),
         expect="a: O(n²), b: O(n log n), c: O(n).")
]


def fill() -> None:
    register(_T)
