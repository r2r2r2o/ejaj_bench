"""test_0749_etap28_partia4_ma_po_cztery_na_poziom — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap28_partia4_ma_po_cztery_na_poziom():
    """Po partii 4 dziedziny csv/hurtownia/olap/xml mają co najmniej 4 zadania
    na każdym poziomie H/V/U — to domyka wymóg „4 na poziom” z etapu 27."""
    from localbench.tasks import get_tasks, level_letter
    braki = []
    for d in ("csv", "hurtownia", "olap", "xml"):
        licz = {"H": 0, "V": 0, "U": 0}
        for t in get_tasks(domains=[d]):
            L = level_letter(t.level)
            if L in licz and f"-{L.lower()}-" in t.key:
                licz[L] += 1
        for L, n in licz.items():
            if n < 4:
                braki.append((d, L, n))
    assert not braki, braki

