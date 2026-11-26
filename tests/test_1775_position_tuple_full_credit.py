"""test_1775_position_tuple_full_credit — wyodrębnione z tests/test_shard09_f0438_units_interval_tuple.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_position_tuple_full_credit():
    t = get_task('logo-v-pozycja-koncowa')
    assert _evaluate(t, t.solution or '')[0] == 1.0
    assert _evaluate(t, 'Pozycja końcowa to (50, 100), żółw patrzy na wschód.')[0] == 1.0

