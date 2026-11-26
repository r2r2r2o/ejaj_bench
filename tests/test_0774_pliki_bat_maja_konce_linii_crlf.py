"""test_0774_pliki_bat_maja_konce_linii_crlf — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_pliki_bat_maja_konce_linii_crlf():
    """Pliki `.bat` musza miec CRLF — Windows cmd.exe inaczej zle parsuje skrypt.

    Regresja z etapu 35: `Uruchom-Windows.bat` po edycji w Linuxie zostal
    z samymi LF i `goto`/bloki `if` zaczely sie rozjezdzac. Test pilnuje
    WSZYSTKICH plikow .bat w korzeniu repo, zeby nie trzeba bylo o tym pamietac
    przy kazdej zmianie.
    """
    from pathlib import Path

    root = Path(__file__).resolve().parent.parent
    pliki = sorted(root.glob("*.bat"))
    assert pliki, "brak plikow .bat w repozytorium"
    zle = []
    for p in pliki:
        raw = p.read_bytes()
        crlf = raw.count(b"\r\n")
        lf = raw.count(b"\n")
        if crlf != lf:                      # kazdy LF musi byc czescia CRLF
            zle.append((p.name, crlf, lf))
        if b"\r\r\n" in raw:                # podwojny CR tez psuje cmd
            zle.append((p.name, "CRCRLF", 0))
    assert not zle, f"pliki .bat bez CRLF: {zle}"

