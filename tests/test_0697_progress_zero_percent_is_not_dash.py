"""test_0697_progress_zero_percent_is_not_dash — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_zero_percent_is_not_dash(capsys):
    """Ocena 0,0% to PRAWIDŁOWY wynik, nie brak danych.

    Klasyczna pułapka Pythona: `if score:` jest fałszywe dla 0.0, więc model,
    który nie zaliczył ANI JEDNEGO zadania, dostawał w kolumnie myślnik —
    wyglądało to jakby benchmark nie działał. Analogicznie dla tok/s == 0.
    """
    from localbench.quality import _progress_line

    class _T:
        key = "x"
        domain = "logika"
        level = 2

    rec = {"score": 0.0, "decode_tps": 0.0, "tokens_out": 0, "wall_s": 1.0}
    _progress_line(1, 3, _T(), [rec], 1.0, 0.0, last=rec)
    out = capsys.readouterr().out
    assert "0.00%" in out, f"zero powinno być widoczne jako 0.00%, jest: {out}"
    assert "—" not in out, "myślnik rezerwujemy dla BRAKU danych"

