"""test_0688_progress_mark_reflects_score — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_mark_reflects_score():
    """+/±/- muszą odpowiadać ocenie, bo to jest sygnał dla człowieka w logu."""
    from localbench.quality import MARK_FAIL, MARK_PART, MARK_PASS, _mark

    assert _mark({"score": 1.0}) == MARK_PASS
    assert _mark({"score": 0.8}) == MARK_PART
    assert _mark({"score": 0.5}) == MARK_FAIL      # próg 2/3: połowa to już porażka
    assert _mark({"score": 0.0}) == MARK_FAIL
    assert _mark({"score": 0.0, "error": True, "detail": "BLAD: timeout"}) == "!"
    assert _mark({"score": 0.0, "error": True, "detail": "POMINIĘTO: brak gcc"}) == "~"
    assert _mark(None) == " "

