"""test_1649_reference_mentions_forcenew — wyodrębnione z tests/test_shard09_f0400_count_slots.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import pytest

KEYS = ['terraform-u-for-each-pulapka', 'terraform-h-licznik-indeks',
        'terraform-v-licznik-a-for-each', 'terraform-h-licznik-na-mapie']


@pytest.mark.parametrize('key', KEYS)
def test_reference_mentions_forcenew(key):
    t = get_task(key)
    assert 'ForceNew' in (t.solution or '')

