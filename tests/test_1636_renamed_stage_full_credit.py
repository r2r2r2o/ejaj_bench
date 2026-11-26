"""test_1636_renamed_stage_full_credit — wyodrębnione z tests/test_shard09_f0397_stage_alias.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'dockerfile'


def _ref():
    t = get_task(KEY)
    return t, t.solution or t.expect or ''


def test_renamed_stage_full_credit():
    t, r = _ref()
    mut = r.replace('AS build', 'AS dependencies').replace('--from=build', '--from=dependencies')
    assert _evaluate(t, mut)[0] == 1.0

