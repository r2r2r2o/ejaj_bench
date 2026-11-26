"""test_1768_corr_prompt_zero — wyodrębnione z tests/test_shard09_f0437_zero_correlation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

CORR = 'stat-korelacja'


def test_corr_prompt_zero():
    assert _evaluate(get_task(CORR), get_task(CORR).prompt or '')[0] == 0.0

