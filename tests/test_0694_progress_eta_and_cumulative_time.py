"""test_0694_progress_eta_and_cumulative_time — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _rows(out):
    return [ln for ln in out.splitlines() if "/" in ln and ln.strip()[:1].isdigit()]


def test_progress_eta_and_cumulative_time(capsys):
    """Kolumna `łącznie` rośnie, a `ETA` maleje w miarę postępu."""
    from localbench.quality import _progress_line

    class _T:
        key = "x"
        domain = "logika"
        level = 2

    recs, out = [], ""
    for i in range(1, 5):
        rec = {"score": 1.0, "decode_tps": 10.0, "tokens_out": 50, "wall_s": 10.0}
        recs.append(rec)
        _progress_line(i, 8, _T(), recs, 10.0 * i, 0.0, last=rec)
        out = capsys.readouterr().out
        assert out.strip(), "każdy wiersz musi coś drukować"
    # po 4 zadaniach: łącznie 40s, zostały 4 zadania -> ETA 40s
    ostatni = _rows(out)[-1]
    assert "40s" in ostatni, ostatni
    assert "10s" in ostatni, ostatni

