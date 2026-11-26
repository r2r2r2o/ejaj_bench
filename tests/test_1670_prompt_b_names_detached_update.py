"""test_1670_prompt_b_names_detached_update — wyodrębnione z tests/test_shard09_f0406_property_tracking.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY_B = 'ef-u-konflikt-wspolbieznosci'


def test_prompt_b_names_detached_update():
    p = get_task(KEY_B).prompt or ''
    assert 'ODŁĄCZON' in p and 'Update' in p

