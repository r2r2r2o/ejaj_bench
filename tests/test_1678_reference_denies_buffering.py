"""test_1678_reference_denies_buffering — wyodrębnione z tests/test_shard09_f0408_streaming.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'ef-h-asenumerable-przed-where'


def test_reference_denies_buffering():
    assert 'NIE MATERIALIZUJE' in (get_task(KEY).solution or '')

