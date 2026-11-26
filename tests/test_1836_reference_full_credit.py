"""test_1836_reference_full_credit — wyodrębnione z tests/test_shard09_f0454_octagon_comment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-h-wielokat-wewnetrzny'


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0

