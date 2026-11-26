"""test_1807_prompt_partial — wyodrębnione z tests/test_shard09_f0447_fwer.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-u-wielokrotne-testowanie'


PASS = 2 / 3


def test_prompt_partial():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] < PASS

