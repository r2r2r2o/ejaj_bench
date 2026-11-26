"""test_0790_kod_lru_ma_limit_ponizej_sufitu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kod_lru_ma_limit_ponizej_sufitu():
    """`kod-lru` potrzebował więcej niż 2100 tokenów na sam kod (bez wyjaśnień)."""
    from localbench.tasks import get_tasks

    zadanie = next(t for t in get_tasks() if t.key == "kod-lru")
    assert zadanie.max_tokens >= 2400

