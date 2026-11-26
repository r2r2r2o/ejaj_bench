"""test_1648_reference_full_credit — wyodrębnione z tests/test_shard09_f0400_count_slots.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

KEYS = ['terraform-u-for-each-pulapka', 'terraform-h-licznik-indeks',
        'terraform-v-licznik-a-for-each', 'terraform-h-licznik-na-mapie']


@pytest.mark.parametrize('key', KEYS)
def test_reference_full_credit(key):
    t = get_task(key)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

