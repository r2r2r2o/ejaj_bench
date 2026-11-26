"""test_1658_reference_full_credit — wyodrębnione z tests/test_shard09_f0403_named_api.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-podstawy'


def test_reference_full_credit():
    t = get_task(KEY)
    assert t is not None
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

