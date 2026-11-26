"""test_1722_float_cast_accepted — wyodrębnione z tests/test_shard09_f0421_cast_required.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

KEY = 'c-pulapka-dzielenie'


def _ocen(src):
    return _evaluate(get_task(KEY), '```c\n' + src + '\n```')


def test_float_cast_accepted():
    t = get_task(KEY)
    assert _ocen((t.solution or '').replace('(double)7 / 2', '(float)7 / 2'))[0] == 1.0

