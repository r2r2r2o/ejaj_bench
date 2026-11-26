"""test_1665_prompt_pins_version — wyodrębnione z tests/test_shard09_f0405_projection_version.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'ef-u-n-plus-jeden-projekcja'


def test_prompt_pins_version():
    assert 'EF Core 3.x' in (get_task(KEY).prompt or '')

