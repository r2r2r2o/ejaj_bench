"""instr-h-zakaz-cyfr — Instrukcje: odpowiedź bez cyfr (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
from localbench.static_eval import must_have
import re

def _zakaz_cyfr(text: str, reference: str = '') -> tuple[float, str]:
    """Cyfry w całej odpowiedzi oraz jawny wynik słowny; negacje heurystyczne."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    if any(c.isdigit() for c in body):
        return 0.0, 'cyfry są zakazane w całej odpowiedzi'
    correct = re.search(r'\bszescdziesiat\s+trzy\b', body)
    wrong = re.search(r'\bszescdziesiat\s+(?:jeden|jedna|dwa|dwie|cztery|piec|szesc|siedem|osiem|dziewiec)\b', body)
    if not correct or wrong:
        return 0.0, 'brak jednoznacznego wyniku sześćdziesiąt trzy'
    ok = must_have([
        ['slownie', 'slowny', 'slowami'],
        ['cyfr'],
        ['punktor', 'numeracj', 'daty', 'jednostki'],
    ])(body, reference)
    return ok

_T: list[Task] = [
    Task(key="instr-h-zakaz-cyfr", domain="instrukcje", difficulty=3, tags=["edge", "statyczna"],
             title="Instrukcje: odpowiedź bez cyfr (hard)",
             prompt=(
                 "Masz opisać wynik dziewięciu pomnożonych przez siedem, nie używając żadnej "
                 "cyfry w całej odpowiedzi. Podaj wynik słownie i wyjaśnij, gdzie łatwo się pomylić."
             ),
             max_tokens=500,
             evaluator=_zakaz_cyfr,
             solution='Podaj wynik słownie: „sześćdziesiąt trzy”. Nie używaj cyfr także w numeracji listy; wybierz punktory. Uwaga na daty i jednostki.',
             expect="Sześćdziesiąt trzy; unikać cyfr w całej odpowiedzi, także w numeracji.")
]


def fill() -> None:
    register(_T)
