"""test_0714_etap24_poz_kolor_nie_rozjezdza_kolumn — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap24_poz_kolor_nie_rozjezdza_kolumn(monkeypatch):
    monkeypatch.setenv("FORCE_COLOR", "1")
    monkeypatch.setenv("TERM", "xterm-256color")
    """ANSI nie może psuć szerokości kolumny — dopełnianie przed kolorowaniem."""
    from localbench.quality import _ansi_pad, _level_paint

    painted = _level_paint("B")
    padded = _ansi_pad(painted, 3)
    assert "B" in padded
    assert padded.startswith("\033[")           # kolor zostaje
    import re as _re

    tekst = _re.sub(r"\033\[[0-9;]*m", "", padded)  # to, co widzi człowiek
    assert len(tekst) == 3, f"widoczna szerokość ma być 3, jest {len(tekst)!r} ({tekst!r})"

