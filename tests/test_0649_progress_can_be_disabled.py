"""test_0649_progress_can_be_disabled — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_can_be_disabled(capsys):
    """`progress=False` musi wyciszyć linie (do skryptów/CI)."""
    from localbench.quality import _progress_line

    assert _progress_line(1, 1, None, [], 0.0, 0.0) is None
    assert "1/1" in capsys.readouterr().out

