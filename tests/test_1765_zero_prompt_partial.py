"""test_1765_zero_prompt_partial — wyodrębnione z tests/test_shard09_f0437_zero_correlation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

ZERO = 'prob-zero-jedynka'


PASS = 2 / 3


def test_zero_prompt_partial():
    assert _evaluate(get_task(ZERO), get_task(ZERO).prompt or '')[0] < PASS

