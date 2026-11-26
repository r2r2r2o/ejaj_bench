"""test_0690_progress_header_repeats_every_25_rows — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_header_repeats_every_25_rows(capsys):
    """Nagłówek: raz na starcie (`_progress_header`) i co 25 ukończonych zadań."""
    from localbench.quality import PROGRESS_HEADER, _progress_header, _progress_line

    class _T:
        key = "x"
        domain = "logika"
        level = 2

    _progress_header()
    for i in range(1, 52):
        rec = {"key": "x", "score": 1.0, "decode_tps": 1.0, "tokens_out": 1,
               "wall_s": 1.0, "answer": "a"}
        _progress_line(i, 60, _T(), [rec] * i, 0.0, 0.0, last=rec, header_every=25)
    out = capsys.readouterr().out
    # start + po 25 i po 50 ukończonych zadaniach
    assert out.count(PROGRESS_HEADER.strip()) == 3, (
        f"nagłówek powinien wystąpić 3x, jest {out.count(PROGRESS_HEADER.strip())}")

