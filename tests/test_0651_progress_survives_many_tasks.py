"""test_0651_progress_survives_many_tasks — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_survives_many_tasks():
    """113 zadań: linia postępu nie może się wywalić na żadnym indeksie."""
    from localbench.quality import _progress_line

    for i in range(1, 115):
        _progress_line(i, 113, None, [], 0.0, 0.0)   # None => linia domykająca

