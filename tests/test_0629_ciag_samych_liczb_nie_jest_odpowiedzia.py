"""test_0629_ciag_samych_liczb_nie_jest_odpowiedzia — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_ciag_samych_liczb_nie_jest_odpowiedzia():
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    for key in ("mat-rzad", "alg-lis-dlugosc", "ds-hash-probing"):
        task = get_tasks(keys=[key])[0]
        assert _evaluate(task, "1 2 3 4 5 6 7 8 9 10")[0] <= 0.34, key

