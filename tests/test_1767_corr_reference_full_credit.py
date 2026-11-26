"""test_1767_corr_reference_full_credit — wyodrębnione z tests/test_shard09_f0437_zero_correlation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

CORR = 'stat-korelacja'


def test_corr_reference_full_credit():
    t = get_task(CORR)
    assert _evaluate(t, t.solution or '')[0] == 1.0

