"""test_1700_prompts_state_gil_enabled_assumption — wyodrębnione z tests/test_shard09_f0415_gil_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

V = 'py-v-gil-i-watki'


U = 'py-u-gil-a-watki'


def test_prompts_state_gil_enabled_assumption():
    assert 'standardowym' in (get_task(V).prompt or '')
    assert 'standardowym' in (get_task(U).prompt or '')

