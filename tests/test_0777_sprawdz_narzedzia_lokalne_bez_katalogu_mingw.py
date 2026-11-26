"""test_0777_sprawdz_narzedzia_lokalne_bez_katalogu_mingw — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_sprawdz_narzedzia_lokalne_bez_katalogu_mingw():
    """Brak tools/mingw64 to normalna sytuacja (Linux) — nie wolno jej zglaszac jako blad."""
    from localbench import native

    wynik = native.sprawdz_narzedzia_lokalne()
    assert wynik["listdir_ok"] is True
    assert wynik["brakujace_dll"] == []

