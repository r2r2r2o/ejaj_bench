"""test_0661_static_eval_partial_score — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_static_eval_partial_score():
    """Pojedynczy trafiony fragment nie może dać zaliczenia."""
    from localbench.static_eval import must_have

    ev = must_have(["a1", "b2", "c3", "d4"])
    assert ev("jest tylko a1")[0] == 0.25

