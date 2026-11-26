"""test_0628_liczby_polski_format — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.util import numbers
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_liczby_polski_format():
    """„0,125” to ułamek, „1 234” to tysiące, „1 2 3” to trzy liczby."""
    from localbench.util import numbers

    assert numbers("0,125") == [0.125]
    assert numbers("1 234") == [1234.0]
    assert numbers("1 2 3") == [1.0, 2.0, 3.0]
    assert numbers("A = 8, B = 19, K = 2") == [8.0, 19.0, 2.0]
    assert numbers("−5") == [-5.0]

