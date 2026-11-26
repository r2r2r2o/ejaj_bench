"""test_1805_reference_says_120_per_client — wyodrębnione z tests/test_shard09_f0446_denominator.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'stat-vhard-3-pulapka-sredniej'


def test_reference_says_120_per_client():
    assert '120' in (get_task(KEY).solution or '')

