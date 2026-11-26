"""test_0743_etap28_wzorce_nowych_zadan_daja_pelny_punkt — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap28_wzorce_nowych_zadan_daja_pelny_punkt():
    """Każde zadanie z partii 28 musi mieć solution oceniane na 1.0 — inaczej
    jest nierozwiązywalne, a model nie ma jak zdobyć punktu."""
    from localbench.tasks import get_tasks
    from localbench.quality import _evaluate
    zle = []
    for d in ("csv", "hurtownia", "olap", "xml"):
        for t in get_tasks(domains=[d]):
            if t.key.split("-")[1] not in "hvu":
                continue
            if not t.solution:
                zle.append((t.key, "brak solution"))
                continue
            sc, det = _evaluate(t, t.solution)
            if sc < 1.0:
                zle.append((t.key, det[:60]))
    assert not zle, zle

