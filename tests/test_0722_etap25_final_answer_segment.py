"""test_0722_etap25_final_answer_segment — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap25_final_answer_segment():
    """Helper znajduje jawne wskazanie wyniku; bez wskazania zwraca None."""
    from localbench.tasks._internal.ext import _final_answer_segment

    assert _final_answer_segment("obliczenia… \\boxed{42}") == "42"
    assert _final_answer_segment("\\boxed{1} potem \\boxed{7}") == "7"      # ostatni wygrywa
    assert _final_answer_segment("Wynik: 12") is not None
    assert _final_answer_segment("Ot taki tekst bez wyniku") is None

