"""test_1810_references_full_credit — wyodrębnione z tests/test_shard09_f0448_polygon_continuity.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEYS = ['logo-kwadrat', 'logo-trojkat', 'logo-gwiazda', 'logo-szesciokat']


def test_references_full_credit():
    for key in KEYS:
        t = get_task(key)
        assert _evaluate(t, t.solution or '')[0] == 1.0, key

