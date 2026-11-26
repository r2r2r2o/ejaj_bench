"""test_1744_prompt_states_upper_barrier — wyodrębnione z tests/test_shard09_f0428_gambler_ruin.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'prawd-u-ruina-gracza'


def test_prompt_states_upper_barrier():
    assert 'bariera' in (get_task(KEY).prompt or '').lower()

