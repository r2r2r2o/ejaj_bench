"""test_1783_prompts_partial — wyodrębnione z tests/test_shard09_f0441_pvalue.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

A = 'stat-p-wartosc'


B = 'stat-h-pvalue-to-nie-szanse'


PASS = 2 / 3


def test_prompts_partial():
    for key in (A, B):
        t = get_task(key)
        assert _evaluate(t, t.prompt or '')[0] < PASS, key

