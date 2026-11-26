"""test_0713_etap24_poz_jest_kolorowane_gradientem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap24_poz_jest_kolorowane_gradientem(monkeypatch):
    monkeypatch.setenv("FORCE_COLOR", "1")   # poza TTY kolor jest wyłączony
    monkeypatch.setenv("TERM", "xterm-256color")
    """Kolumna `poz` ma nieść kolor rosnący „ostrością” od B (najłatwiejsze) do U.

    Sprawdzamy dwie rzeczy naraz: (1) każdy poziom dostaje inny kod ANSI,
    (2) kolejność kodów odpowiada kolejności poziomów (nie ma dwóch takich samych).
    """
    from localbench.quality import LEVEL_COLOR, LEVEL_COLOR_FALLBACK, _level_paint

    litery = ("B", "E", "M", "H", "V", "U")
    kody = [LEVEL_COLOR[p] for p in litery]
    assert len(set(kody)) == 6, f"poziomy muszą mieć różne kolory, jest: {kody}"
    assert all(k.startswith("\033[") for k in kody)

    # B = zieleń, E = cyjan, M = żółty, H = pomarańcz, V = czerwień, U = magenta
    assert LEVEL_COLOR["B"] == "\033[92m" and LEVEL_COLOR["H"] == "\033[38;5;208m"
    assert LEVEL_COLOR["V"] == "\033[91m" and LEVEL_COLOR["U"] == "\033[95m"

    # fallback (TERM bez 256 kolorów) nadal musi być kolorem, nie gołym tekstem
    assert LEVEL_COLOR_FALLBACK["H"].startswith("\033[")

    # pomalowany poziom = kod + litera + reset
    painted = _level_paint("H")
    assert painted.startswith(LEVEL_COLOR["H"]) and painted.endswith("\033[0m")
    assert "H" in painted

    # litera bez koloru (np. nieznany poziom) też musi zadziałać
    assert "?" in _level_paint("?")

