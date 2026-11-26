"""test_0730_etap26_przemieszanie_jest_deterministyczne — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap26_przemieszanie_jest_deterministyczne():
    """To samo ziarno = identyczna kolejność; inne ziarno = inna."""
    from localbench.plan import interleave
    from localbench.tasks import all_tasks

    ts = all_tasks()
    a = [t.key for t in interleave(ts, seed=42)]
    b = [t.key for t in interleave(ts, seed=42)]
    c = [t.key for t in interleave(ts, seed=7)]
    assert a == b, "ten sam seed musi dać ten sam plan"
    assert a != c, "inny seed powinien dać inną kolejność"

