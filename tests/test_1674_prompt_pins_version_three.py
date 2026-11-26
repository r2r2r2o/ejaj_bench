"""test_1674_prompt_pins_version_three — wyodrębnione z tests/test_shard09_f0407_filtered_include.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'ef-v-include-i-filtrowanie-nawigacji'


def test_prompt_pins_version_three():
    assert 'wersji 3' in (get_task(KEY).prompt or '')

