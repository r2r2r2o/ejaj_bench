"""test_1684_reference_names_tracked_entities — wyodrębnione z tests/test_shard09_f0410_entity_projection.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'ef-v-tracking-a-projekcja'


def test_reference_names_tracked_entities():
    assert 'CAŁE ENCJE' in (get_task(KEY).solution or '')

