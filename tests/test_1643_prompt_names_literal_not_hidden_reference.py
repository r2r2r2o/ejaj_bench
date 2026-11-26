"""test_1643_prompt_names_literal_not_hidden_reference — wyodrębnione z tests/test_shard09_f0399_interpolation_visible.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'terraform-v-depends-on'


def test_prompt_names_literal_not_hidden_reference():
    assert 'LITERAŁ' in (get_task(KEY).prompt or '')

