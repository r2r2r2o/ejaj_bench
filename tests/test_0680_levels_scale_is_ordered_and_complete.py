"""test_0680_levels_scale_is_ordered_and_complete — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_levels_scale_is_ordered_and_complete():
    from localbench.tasks import LEVELS, level_letter, level_name

    assert [LEVELS[n][0] for n in range(1, 7)] == list("BEMHVU")
    assert level_letter(1) == "B" and level_name(6) == "ultra hard"
    assert level_letter(99) == "?"          # nieznany poziom nie wywala logu

