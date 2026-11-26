"""test_0696_progress_cumulative_score_matches_summary — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_cumulative_score_matches_summary(capsys):
    """`wynik śr.` w ostatnim wierszu MUSI zgadzać się z podsumowaniem przebiegu.

    Dwie różne definicje średniej (np. jedna z błędami w mianowniku, druga bez)
    to najgorszy rodzaj rozjazdu — użytkownik widzi 62,5% w logu i 60,0% w raporcie
    i traci zaufanie do całości.
    """
    from localbench.quality import _progress_line, summarize

    class _T:
        key = "x"
        domain = "logika"
        level = 3
        difficulty = 2

    scores = [1.0, 0.5, 0.0, 1.0, 0.25, 0.0, 1.0]
    recs = []
    for i, score in enumerate(scores, start=1):
        rec = {"key": f"z{i}", "domain": "logika", "level": 3, "difficulty": 2,
               "score": score, "decode_tps": 10.0, "tokens_out": 10, "wall_s": 2.0}
        recs.append(rec)
        _progress_line(i, len(scores), _T(), recs, 2.0 * i, 0.0, last=rec)
    out = capsys.readouterr().out

    podsumowanie = summarize(recs)
    oczekiwana = f"{podsumowanie['pct']:.2f}%"
    ostatnia = out.splitlines()[-1]
    assert oczekiwana in ostatnia, (
        f"log pokazuje coś innego niż podsumowanie ({oczekiwana}): {ostatnia}")

    # błąd infrastruktury nie może zmienić średniej
    skip = {"key": "z8", "domain": "logika", "level": 3, "difficulty": 2, "score": 0.0,
            "error": True, "detail": "POMINIĘTO", "decode_tps": 1.0, "tokens_out": 1,
            "wall_s": 1.0}
    recs.append(skip)
    _progress_line(len(recs), len(recs), _T(), recs, 20.0, 0.0, last=skip)
    out = capsys.readouterr().out
    assert oczekiwana in out.splitlines()[-1], "pominięte zadanie zmieniło średnią"

