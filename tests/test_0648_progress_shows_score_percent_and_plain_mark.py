"""test_0648_progress_shows_score_percent_and_plain_mark — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_shows_score_percent_and_plain_mark(capsys):
    """`test` = wynik TEGO zadania, `wynik śr.` = średnia ze WSZYSTKICH dotychczasowych."""
    from localbench.quality import _progress_line

    class _T:
        key = "x"
        domain = "logika"
        level = 3

    # 1) pełny punkt — w `test` sam znak, w `wynik śr.` 100%
    rec = {"score": 1.0, "decode_tps": 10.0, "tokens_out": 10, "wall_s": 1.0}
    _progress_line(1, 1, _T(), [rec], 1.0, 1.0, last=rec)
    out = capsys.readouterr().out
    assert "100.00%" in out and "+" in out
    assert "± " not in out          # przy + nie ma zbędnego procentu w kolumnie test

    # 2) częściowy (powyżej progu 2/3) — procent w kolumnie `test`
    rec = {"score": 0.75, "decode_tps": 10.0, "tokens_out": 10, "wall_s": 1.0}
    _progress_line(1, 1, _T(), [rec], 1.0, 0.75, last=rec)
    out = capsys.readouterr().out
    assert "± 75%" in out and "75.00%" in out

    # 3) trzy zadania z różnymi ocenami — `wynik śr.` to średnia narastająca
    recs, out = [], ""
    for i, score in enumerate((1.0, 1.0, 0.0), start=1):
        recs.append({"score": score, "decode_tps": 10.0, "tokens_out": 10, "wall_s": 1.0})
        _progress_line(i, 3, _T(), recs, 3.0, 1.0, last=recs[-1])
        out = capsys.readouterr().out
        oczekiwana = {1: "100.00%", 2: "100.00%", 3: "66.67%"}[i]
        assert oczekiwana in out, f"zadanie {i}: {out}"
    # ostatnia linia to średnia z całości, nie ocena ostatniego zadania
    assert "66.67%" in out.splitlines()[-1], out.splitlines()[-1]

    # 4) pominięte zadanie nie psuje średniej i nie ma oceny w kolumnie wynik
    skip = {"score": 0.0, "error": True, "detail": "POMINIĘTO: brak kotlinc",
            "decode_tps": 10.0, "tokens_out": 10, "wall_s": 1.0}
    _progress_line(1, 1, _T(), [skip], 1.0, 0.0, last=skip)
    out = capsys.readouterr().out
    assert "~" in out and "—" in out, out

