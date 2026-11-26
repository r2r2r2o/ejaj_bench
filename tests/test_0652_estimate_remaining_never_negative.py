"""test_0652_estimate_remaining_never_negative — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_estimate_remaining_never_negative():
    """ETA nie może być ujemna, gdy index > total (koniec serii)."""
    import inspect
    from localbench import quality

    src = inspect.getsource(quality._progress_line)
    assert "max(0" in src or "index > total" in src

