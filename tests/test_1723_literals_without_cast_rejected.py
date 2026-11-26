"""test_1723_literals_without_cast_rejected — wyodrębnione z tests/test_shard09_f0421_cast_required.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

KEY = 'c-pulapka-dzielenie'


def _ocen(src):
    return _evaluate(get_task(KEY), '```c\n' + src + '\n```')


def test_literals_without_cast_rejected():
    t = get_task(KEY)
    assert _ocen((t.solution or '').replace('(double)7 / 2', '7.0 / 2.0'))[0] == 0.0

