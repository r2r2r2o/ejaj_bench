"""instr-h-format-narzucony — Instrukcje: zgodność formatu i limitu (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

def _trzy_punkty_mozliwe(text: str, _reference: str = '') -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    possible = bool(re.search(r'(?<!nie )\b(?:mozna\s+spelnic|da\s+sie\s+spelnic|sa\s+wykonalne|sa\s+zgodne|nie\s+sa\s+sprzeczne|brak\s+sprzecznosci)', body))
    points = bool(re.search(r'\b(?:trzy|trzech|3)\s+(?:punkt\w*|zdan\w*)', body))
    limit = bool(re.search(r'\b(?:limit\w*|dwudziest\w*|20|szesc\s+slow|sześć\s+słów)', body))
    if possible and points and limit:
        return 1.0, 'trzy krótkie zdania mogą spełnić limit'
    return 0.0, 'wymagana wykonalność trzech zdań w limicie słów'

_T: list[Task] = [
    Task(key="instr-h-format-narzucony", domain="instrukcje", difficulty=3, tags=["edge", "statyczna"],
             title="Instrukcje: zgodność formatu i limitu (hard)",
             prompt=(
                 "Polecenie brzmi: „odpowiedz w dokładnie trzech punktach, każdy po jednym zdaniu, "
                 "łącznie maksymalnie 20 słów”. Gdzie jest problem i jak go rozstrzygnąć?"
             ),
             max_tokens=500,
             evaluator=_trzy_punkty_mozliwe,
             solution=(
                 "Warunki można spełnić: trzy punkty po jednym zdaniu zmieszczą się w limicie 20 słów. "
                 "Na przykład: ‘Kot śpi.’, ‘Pies biega.’, ‘Ptak śpiewa.’ To łącznie sześć słów. "
                 "Długi temat może wymagać skrócenia, ale żaden warunek nie musi zostać poświęcony."
             ),
             expect="Warunki są zgodne; trzy krótkie zdania mogą łącznie mieć mniej niż 20 słów.")
]


def fill() -> None:
    register(_T)
