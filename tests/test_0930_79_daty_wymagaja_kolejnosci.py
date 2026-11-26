"""test_0930_79_daty_wymagaja_kolejnosci — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_79_daty_wymagaja_kolejnosci():
    """#79 (ocena, core.py:28-36): lata w złej kolejności dawały 1.0."""
    from localbench.tasks import get_task

    t = get_task("wiedza-daty")
    assert t.evaluator("2004\n1989\n1969", "")[0] == 1.0
    assert t.evaluator(t.solution or t.expect, "")[0] == 1.0
    for zle in ("1969 / 1989 / 2004", "1989 / 2004 / 1969", "2004 / 1969 / 1989"):
        assert t.evaluator(zle, "")[0] < 2 / 3, (zle, t.evaluator(zle, ""))
    assert t.evaluator("2004 / 1989 / nie 1969", "")[0] == 0.0

