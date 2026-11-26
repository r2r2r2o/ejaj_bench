"""test_0646_progress_row_describes_its_own_task — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_row_describes_its_own_task(capsys):
    """Wiersz musi opisywać SWOJE zadanie, nie poprzednie.

    To był realny błąd: linia była drukowana PRZED wykonaniem zadania, więc
    kolumny wynik/tok/s dotyczyły zadania poprzedniego, a pierwszy wiersz był pusty.
    """
    from localbench.quality import _progress_line

    class _T:
        key = "zadanie-drugie"
        domain = "logika"
        level = 4

    pierwsze = {"key": "zadanie-pierwsze", "score": 0.0, "decode_tps": 5.0,
                "tokens_out": 10, "wall_s": 1.0}
    drugie = {"key": "zadanie-drugie", "score": 1.0, "decode_tps": 30.0,
              "tokens_out": 200, "wall_s": 9.0}
    _progress_line(2, 2, _T(), [pierwsze, drugie], 10.0, 1.0, last=drugie)
    out = capsys.readouterr().out

    import re as _re

    # `wynik śr.` liczy się z OBU ukończonych zadań: (0.0 + 1.0) / 2 = 50.0%
    oceny = _re.findall(r"\d+\.\d\d%", out)
    assert oceny == ["50.00%"], f"średnia ma obejmować oba zadania, jest {oceny}"
    assert "30.0" in out and "200" in out
    assert "5.0" not in out              # tok/s poprzedniego zadania też nie

