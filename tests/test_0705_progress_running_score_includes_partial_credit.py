"""test_0705_progress_running_score_includes_partial_credit — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_running_score_includes_partial_credit(capsys):
    """`wynik śr` w logu uwzględnia częściową odpowiedź i jej wagę."""
    from localbench.quality import _progress_line

    class _T:
        key = "x"
        domain = "logika"

        def __init__(self, level):
            self.level = level

    recs = []
    for i, (score, level) in enumerate(((1.0, 1), (0.5, 6)), start=1):
        rec = {"score": score, "level": level, "decode_tps": 10.0, "tokens_out": 10, "wall_s": 1.0}
        recs.append(rec)
        _progress_line(i, 2, _T(level), recs, 1.0 * i, 0.0, last=rec)
    last_line = capsys.readouterr().out.splitlines()[-1]
    assert "± 50%" in last_line
    assert "66.67%" in last_line, last_line

