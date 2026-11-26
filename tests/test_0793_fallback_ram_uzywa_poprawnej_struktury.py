"""test_0793_fallback_ram_uzywa_poprawnej_struktury — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_fallback_ram_uzywa_poprawnej_struktury():
    """`MEMORYSTATUSEX` musi mieć 9 pól — inaczej `ullTotalPhys` czyta śmieci.

    Wcześniejsza wersja używała `(c_ulonglong * 8)`, co dawało `ullTotalPhys`
    spod złego offsetu (dwa DWORD-y na początku struktury).
    """
    import ast as _ast
    import inspect

    from localbench import runner

    # `_ram_gb_fallback` to teraz cienka nakladka na `_ram_gb_zrodlo` — struktura
    # `MEMORYSTATUSEX` zyje w tej drugiej, wiec test musi celowac tam.
    zrodlo = inspect.getsource(runner._ram_gb_zrodlo)
    drzewo = _ast.parse(zrodlo)
    pola = [
        n.value for n in _ast.walk(drzewo)
        if isinstance(n, _ast.Constant) and isinstance(n.value, str) and n.value.startswith("ull")
    ]
    assert "ullTotalPhys" in pola, "brak pola ullTotalPhys w strukturze"
    assert len(pola) == 7, f"oczekiwano 7 pól DWORDLONG, jest {len(pola)}: {pola}"

