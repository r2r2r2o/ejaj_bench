"""test_0929_78_stolice_oceniaja_relacje_nie_obecnosc_slow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_78_stolice_oceniaja_relacje_nie_obecnosc_slow():
    """#78 (ocena, core.py:19-27): zamiana wszystkich par dawała 1.0."""
    from localbench.tasks import get_task

    t = get_task("wiedza-stolice")
    ok = "Australia: Canberra\nKanada: Ottawa\nBrazylia: Brasilia\nIndie: Delhi"
    assert t.evaluator(ok, "")[0] == 1.0
    assert (t.solution or t.expect) and t.evaluator(t.solution or t.expect, "")[0] == 1.0
    zamiana = "Australia: Ottawa, Kanada: Canberra, Brazylia: New Delhi, Indie: Brasília"
    assert t.evaluator(zamiana, "")[0] == 0.0, "zamiana par NIE może dawać punktu"
    assert t.evaluator("Canberra, Ottawa, Brasília, New Delhi", "")[0] == 0.0
    assert t.evaluator("Nie " + (t.solution or t.expect), "")[0] == 0.0
    assert t.evaluator("Australia: nie Canberra\nKanada: Ottawa\n", "")[0] == 0.0

