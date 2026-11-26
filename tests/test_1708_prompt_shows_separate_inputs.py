"""test_1708_prompt_shows_separate_inputs — wyodrębnione z tests/test_shard09_f0417_const_pooling.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'py-h-is-a-rowne'


def test_prompt_shows_separate_inputs():
    assert 'OSOBNYCH' in (get_task(KEY).prompt or '')

