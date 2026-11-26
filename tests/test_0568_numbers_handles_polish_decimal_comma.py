"""test_0568_numbers_handles_polish_decimal_comma — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.util import numbers
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_numbers_handles_polish_decimal_comma():
    assert 6.0 in numbers("Odpowiedź: 6 uczniów")
    assert 413.0 in numbers("Wynik: 413")
    assert 1.5 in numbers("średnia to 1,5")

