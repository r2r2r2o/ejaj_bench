"""windbg-callstack — WinDbg: czytanie stosu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

STATIC = ["statyczna"]

def _windbg_stack(text: str, _reference: str = '') -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics
    t = fold_diacritics((text or '').lower())
    stack = bool(re.search(r'(?<![\w!])k(?:b|v)?(?!\w)', t))
    missing = bool(re.search(r'\b(?:brak|bez|niedostepn|nie\s+ma)\w*', t)) and bool(re.search(r'nazw|symbol|pdb', t)) and bool(re.search(r'adres|nazw|lini|danych typ', t))
    server = bool(re.search(r'\.symfix\b|msdl\.microsoft\.com', t))
    good = stack and missing and server
    return (1.0 if good else 0.0), f'stos={stack}, brak_symboli={missing}, serwer={server}'

_T: list[Task] = [
    Task(key="windbg-callstack", domain="windbg", difficulty=2, tags=STATIC,
             title="WinDbg: czytanie stosu",
             prompt=("Jak odczytać stos wywołań w WinDbg i co oznacza brak symboli? Podaj komendę "
                     "do załadowania symboli z serwera Microsoftu."),
             max_tokens=500,
             evaluator=_windbg_stack,
             expect="Stos: `k` / `kb` / `kv`. Brak symboli = adresy bez nazw funkcji. "
                    "`.symfix; .reload` ustawia serwer symboli Microsoftu "
                    "(`srv*C:\\symbols*https://msdl.microsoft.com/download/symbols`).")
]


def fill() -> None:
    register(_T)
