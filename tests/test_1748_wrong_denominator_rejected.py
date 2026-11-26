"""test_1748_wrong_denominator_rejected — wyodrębnione z tests/test_shard09_f0429_equivalent_fractions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,wrong', [
    ('stat-rozklad-dwumianowy', '1/40'),   # F0430: zły mianownik
    ('prob-iloczyn-trojki', '1/80'),       # F0430: zły mianownik
    ('stat-rozklad-dwumianowy', '3/8'),    # zła wartość
    ('stat-rozklad-dwumianowy', '2/0'),    # dzielenie przez zero
])
def test_wrong_denominator_rejected(key, wrong):
    assert _evaluate(get_task(key), f'Odpowiedź: {wrong}')[0] == 0.0

