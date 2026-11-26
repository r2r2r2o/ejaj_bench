"""test_0695_progress_no_eta_on_last_row — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_no_eta_on_last_row(capsys):
    """Na ostatnim zadaniu ETA nie ma sensu — ma być myślnik."""
    from localbench.quality import _progress_line

    class _T:
        key = "x"
        domain = "logika"
        level = 2

    rec = {"score": 1.0, "decode_tps": 10.0, "tokens_out": 50, "wall_s": 7.0}
    _progress_line(1, 1, _T(), [rec], 7.0, 0.0, last=rec)
    out = capsys.readouterr().out
    assert "—" in out, out

