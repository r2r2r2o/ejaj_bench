"""test_0873_wynik_niewazony_ma_dwa_miejsca_po_przecinku — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wynik_niewazony_ma_dwa_miejsca_po_przecinku():
    """`pct_unweighted` też ma 2 miejsca — wymóg użytkownika dotyczy WSZYSTKICH wyników.

    Wada #22 (zmierzona): `summarize()` zwracał `pct` zaokrąglony do 2 miejsc,
    ale `pct_unweighted` do **jednego** (`round(..., 1)`). Ten sam plik JSON
    zawierał `66.67` i `66.7` obok siebie, a to pole jest dokumentowane jako
    nośnik porównań z archiwum (`docs/przewodnik.md`).
    """
    from localbench.quality import summarize

    recs = [
        {"key": "a", "domain": "d", "difficulty": 1, "level": "B", "score": 1.0},
        {"key": "b", "domain": "d", "difficulty": 1, "level": "B", "score": 1.0},
        {"key": "c", "domain": "d", "difficulty": 1, "level": "B", "score": 0.0},
    ]
    r = summarize(recs)
    assert r["pct"] == 66.67
    assert r["pct_unweighted"] == 66.67, f"{r['pct_unweighted']} — ma być 66.67, nie 66.7"

    # wynik, który przy 1 miejscu wyglądałby na pełny: 2/3 = 66.67, nie 66.7
    recs2 = [
        {"key": "a", "domain": "d", "difficulty": 2, "level": "E", "score": 1.0},
        {"key": "b", "domain": "d", "difficulty": 2, "level": "E", "score": 1.0},
        {"key": "c", "domain": "d", "difficulty": 2, "level": "E", "score": 1.0},
        {"key": "d", "domain": "d", "difficulty": 2, "level": "E", "score": 0.0},
    ]
    assert summarize(recs2)["pct_unweighted"] == 75.0

