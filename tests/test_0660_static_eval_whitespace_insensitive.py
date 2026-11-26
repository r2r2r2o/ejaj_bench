"""test_0660_static_eval_whitespace_insensitive — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_static_eval_whitespace_insensitive():
    """Kod z różnymi wcięciami musi być oceniony tak samo."""
    from localbench.static_eval import must_have

    ev = must_have(["dotnet pack"])
    assert ev("dotnet   pack\n-c   Release")[0] == 1.0

