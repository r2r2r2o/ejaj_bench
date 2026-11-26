"""windbg-pulapka-symbole — Pułapka WinDbg: brak symboli a debugowanie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

STATIC = ["statyczna"]

def _windbg_symbols(text: str, _reference: str = '') -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics
    t = fold_diacritics((text or '').lower())
    absent = bool(re.search(r'\b(?:brak|bez|niezgodn|niepoprawn)\w*', t)) and bool(re.search(r'pdb|symbol', t))
    stack = bool(re.search(r'stos|stack|ramek|ramk', t))
    names = bool(re.search(r'nazw|funkcj', t))
    limited = bool(re.search(r'niedostep|adres|offset|ograniczon|nieczyteln', t))
    good = absent and stack and names and limited
    return (1.0 if good else 0.0), f'brak_symboli={absent}, stos={stack}, nazwy={names}, ograniczenia={limited}'

_T: list[Task] = [
    Task(key="windbg-pulapka-symbole", domain="windbg", difficulty=3,
             tags=STATIC + ["edge"],
             title="Pułapka WinDbg: brak symboli a debugowanie",
             prompt=("Dlaczego debugowanie bez poprawnych symboli (PDB) jest mylące? Co się dzieje "
                     "ze stosem i nazwami funkcji?"),
             max_tokens=700,
             evaluator=_windbg_symbols,
             expect="Bez PDB debugger pokazuje tylko adresy zamiast nazw funkcji, więc stos jest "
                    "nieczytelny, a `!analyze` może wskazać zły moduł. Trzeba ustawić ścieżkę "
                    "symboli i zrobić `.reload`.")
]


def fill() -> None:
    register(_T)
