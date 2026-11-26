"""test_1785_posterior_reading_no_credit_b — wyodrębnione z tests/test_shard09_f0441_pvalue.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

B = 'stat-h-pvalue-to-nie-szanse'


PASS = 2 / 3


WRONG_B = ('p = 0,03 to 3% szans, że różnica wynika z przypadku — hipoteza zerowa o braku '
           'różnic jest więc prawie na pewno fałszywa. Gdyby zebrać większą próbę, szanse by '
           'spadły, a wielkość efektu mówi sama za siebie.')


def test_posterior_reading_no_credit_b():
    assert _evaluate(get_task(B), WRONG_B)[0] < PASS

