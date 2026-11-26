"""test_1667_reference_a_full_credit — wyodrębnione z tests/test_shard09_f0406_property_tracking.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY_A = 'ef-v-tracking-nadpisuje-zmiany'


def test_reference_a_full_credit():
    t = get_task(KEY_A)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

