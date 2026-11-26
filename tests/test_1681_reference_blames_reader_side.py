"""test_1681_reference_blames_reader_side — wyodrębnione z tests/test_shard09_f0409_reader_stuck.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'ef-v-executeupdate-i-tracker'


def test_reference_blames_reader_side():
    assert 'CZYTAJĄCEGO' in (get_task(KEY).solution or '')

