"""test_0700_token_column_marks_estimates — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_token_column_marks_estimates(capsys):
    """Kolumna `tok wy` = tokeny WYJŚCIOWE (odpowiedź modelu), nie wejściowe.

    Rozróżniamy trzy przypadki, bo mają różną wartość diagnostyczną:
      * `123`  — dokładne `usage.completion_tokens` z serwera,
      * `~7`   — oszacowanie z liczby fragmentów SSE (serwer nie podał usage),
      * `—`    — brak danych (błąd/pominięcie).
    Oszacowanie bywa wielokrotnie zawyżone, więc NIE MOŻE wyglądać jak pomiar.
    """
    from localbench.quality import _progress_line

    class _T:
        key = "x"
        domain = "logika"
        level = 2

    # dokładne
    rec = {"score": 1.0, "decode_tps": 26.4, "tokens_out": 187, "wall_s": 5.0}
    _progress_line(1, 3, _T(), [rec], 5.0, 0.0, last=rec)
    out = capsys.readouterr().out
    assert "187" in out and "~187" not in out, out

    # oszacowane
    rec = {"score": 1.0, "decode_tps": 26.4, "tokens_out": 7, "wall_s": 5.0,
           "tokens_estimated": True}
    _progress_line(1, 3, _T(), [rec], 5.0, 0.0, last=rec)
    out = capsys.readouterr().out
    assert "~7" in out, f"oszacowanie musi być oznaczone tyldą: {out}"

    # brak danych
    rec = {"score": 0.0, "error": True, "detail": "POMINIĘTO", "wall_s": 1.0}
    _progress_line(1, 3, _T(), [rec], 1.0, 0.0, last=rec)
    out = capsys.readouterr().out
    assert "—" in out, out

