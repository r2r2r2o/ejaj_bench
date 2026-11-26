"""test_0647_first_row_has_values — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_first_row_has_values(capsys):
    """Pierwszy wiersz nie może być pusty — właśnie na to zwrócił uwagę użytkownik."""
    from localbench.quality import _progress_line

    class _T:
        key = "pierwsze-zadanie"
        domain = "matematyka"
        level = 2

    rec = {"key": "pierwsze-zadanie", "score": 1.0, "decode_tps": 26.0,
           "tokens_out": 140, "wall_s": 5.0}
    _progress_line(1, 5, _T(), [rec], 5.0, 1.0, last=rec)
    out = capsys.readouterr().out
    assert "100.00%" in out
    assert "26.0" in out and "140" in out and "5s" in out
    assert "—" not in out.splitlines()[-1], out

