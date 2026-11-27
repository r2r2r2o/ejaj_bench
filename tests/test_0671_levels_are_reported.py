"""test_0671_levels_are_reported — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Po konsolidacji sprawdza `by_level` (B/E/M/H/V/U), jedyną skalę obecną
w podsumowaniu.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_levels_are_reported():
    """Każdy poziom 1–6 musi trafić do podsumowania z literą i etykietą."""
    from localbench.quality import summarize
    from localbench.tasks import LEVELS

    records = [{"key": f"t{lvl}", "domain": "logika", "level": lvl, "score": 1.0}
               for lvl in range(1, 7)]
    podsumowanie = summarize(records)
    wynik = podsumowanie["by_level"]
    assert set(wynik) == {"1", "2", "3", "4", "5", "6"}
    for lvl in range(1, 7):
        grupa = wynik[str(lvl)]
        assert grupa["count"] == 1
        assert grupa["pct"] == 100.0
        assert (grupa["num"], grupa["letter"], grupa["label"]) == (lvl, *LEVELS[lvl])
    assert wynik["5"]["letter"] == "V" and wynik["6"]["label"] == "ultra hard"
