"""test_0698_progress_shows_percent_of_all_tests — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_shows_percent_of_all_tests(capsys):
    """Kolumna `#` ma pokazywać numer/total ORAZ procent ukończenia CAŁEGO przebiegu."""
    from localbench.quality import _progress_line

    class _T:
        key = "x"
        domain = "logika"
        level = 2

    rec = {"score": 1.0, "decode_tps": 10.0, "tokens_out": 10, "wall_s": 1.0}
    _progress_line(136, 681, _T(), [rec], 1.0, 0.0, last=rec)
    out = capsys.readouterr().out
    assert "136/681" in out, out
    assert "20%" in out, f"procent całości powinien być 20%, jest: {out}"

    # 681/681 = 100%, a nie 99% (zaokrąglenie w górę/w dół ma sens tylko do 1%)
    _progress_line(681, 681, _T(), [rec], 1.0, 0.0, last=rec)
    out = capsys.readouterr().out
    assert "681/681" in out and "100%" in out, out

    # 1/1000 to 0%, ale NIE może być pustki — użytkownik musi widzieć „0%”
    _progress_line(1, 1000, _T(), [rec], 1.0, 0.0, last=rec)
    out = capsys.readouterr().out
    assert "0%" in out, out

