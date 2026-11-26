"""test_0763_tolerancje_liczbowe_nie_wchlaniaja_innych_liczb — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_tolerancje_liczbowe_nie_wchlaniaja_innych_liczb():
    """Tolerancja oceny liczbowej nie może być szersza niż wymagana precyzja.

    Dwie realne wpadki: `logika-ryzyko` z tol=0,6 przyjmowało „0” jako 16,7%,
    a `stat-hard-1-bayes-medyczny` z tol=0,15 przyjmowało „2” jako 1,94%.
    """
    for key, smiec in (("logika-ryzyko", "0"), ("stat-hard-1-bayes-medyczny", "2")):
        t = get_tasks(keys=[key])[0]
        assert _evaluate(t, smiec)[0] == 0.0, f"{key}: {smiec!r} dostało punkt"
        assert _evaluate(t, t.solution)[0] == 1.0, key

