"""test_1637_dangling_from_reference_loses_group — wyodrębnione z tests/test_shard09_f0397_stage_alias.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'dockerfile'


def _ref():
    t = get_task(KEY)
    return t, t.solution or t.expect or ''


def test_dangling_from_reference_loses_group():
    t, r = _ref()
    score, detail = _evaluate(t, r.replace('--from=build', '--from=deps'))
    assert score < 1.0
    assert 'COPY' in detail or 'from' in detail

