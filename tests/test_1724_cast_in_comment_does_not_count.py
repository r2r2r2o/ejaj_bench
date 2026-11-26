"""test_1724_cast_in_comment_does_not_count — wyodrębnione z tests/test_shard09_f0421_cast_required.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

KEY = 'c-pulapka-dzielenie'


def _ocen(src):
    return _evaluate(get_task(KEY), '```c\n' + src + '\n```')


def test_cast_in_comment_does_not_count():
    t = get_task(KEY)
    fake = (t.solution or '').replace('(double)7 / 2', '7.0 / 2.0') + '\n/* (double) */'
    assert _ocen(fake)[0] == 0.0

