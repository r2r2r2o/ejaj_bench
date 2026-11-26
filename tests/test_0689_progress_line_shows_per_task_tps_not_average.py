"""test_0689_progress_line_shows_per_task_tps_not_average — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_line_shows_per_task_tps_not_average(capsys):
    """W wierszu ma być tok/s TEGO zadania, ocena w %, litera poziomu i znacznik."""
    from localbench.quality import _progress_line

    class _T:
        key = "log-sylogizm-1"
        domain = "logika"
        level = 4

    rec = {"score": 1.0, "decode_tps": 12.3, "tokens_out": 80, "wall_s": 6.5,
           "detail": "ok"}
    _progress_line(1, 10, _T(), [rec], 6.5, 1.0, last=rec)
    out = capsys.readouterr().out

    assert "100.00%" in out                 # wynik modelu w procentach
    assert "+" in out                       # wynik testu
    assert "12.3" in out                    # tok/s tego zadania
    assert "H" in out                       # litera poziomu
    lines = [ln for ln in out.splitlines() if "/10" in ln]
    for ln in lines:
        assert "ETA" not in ln, ln
        assert "±" not in ln, ln

