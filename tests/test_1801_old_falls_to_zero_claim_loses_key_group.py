"""test_1801_old_falls_to_zero_claim_loses_key_group — wyodrębnione z tests/test_shard09_f0445_covariance.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-vhard-2-pulapka-kowariancji'


OLD = ('Zmienną zakłócającą jest temperatura. Po ograniczeniu do lata korelacja spada '
       'niemal do zera, bo znika wspólna zmienność.')


def test_old_falls_to_zero_claim_loses_key_group():
    assert _evaluate(get_task(KEY), OLD)[0] < 1.0

