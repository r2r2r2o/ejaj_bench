"""test_1721_reference_full_credit — wyodrębnione z tests/test_shard09_f0421_cast_required.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

KEY = 'c-pulapka-dzielenie'


def _ocen(src):
    return _evaluate(get_task(KEY), '```c\n' + src + '\n```')


def test_reference_full_credit():
    t = get_task(KEY)
    assert '(double)' in (t.solution or '')
    assert _ocen(t.solution or '')[0] == 1.0

