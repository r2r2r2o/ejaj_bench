"""test_1635_reference_full_credit — wyodrębnione z tests/test_shard09_f0397_stage_alias.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'dockerfile'


def _ref():
    t = get_task(KEY)
    return t, t.solution or t.expect or ''


def test_reference_full_credit():
    t, r = _ref()
    assert _evaluate(t, r)[0] == 1.0

