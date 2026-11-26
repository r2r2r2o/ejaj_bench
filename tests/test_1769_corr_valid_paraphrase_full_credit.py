"""test_1769_corr_valid_paraphrase_full_credit — wyodrębnione z tests/test_shard09_f0437_zero_correlation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

CORR = 'stat-korelacja'


def test_corr_valid_paraphrase_full_credit():
    valid = ('Widać silny dodatni związek liniowy, co nie dowodzi przyczynowości. '
             'Upał napędza zarówno sprzedaż lodów, jak i liczbę kąpieli, a zatem i utonięcia.')
    assert _evaluate(get_task(CORR), valid)[0] == 1.0

