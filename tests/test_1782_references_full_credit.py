"""test_1782_references_full_credit — wyodrębnione z tests/test_shard09_f0441_pvalue.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

A = 'stat-p-wartosc'


B = 'stat-h-pvalue-to-nie-szanse'


def test_references_full_credit():
    for key in (A, B):
        t = get_task(key)
        assert _evaluate(t, t.solution or '')[0] == 1.0, key

