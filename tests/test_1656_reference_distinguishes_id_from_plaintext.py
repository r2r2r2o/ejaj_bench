"""test_1656_reference_distinguishes_id_from_plaintext — wyodrębnione z tests/test_shard09_f0402_secret_reference.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'terraform-v-sekret-w-stanie'


def test_reference_distinguishes_id_from_plaintext():
    t = get_task(KEY)
    assert 'IDENTYFIKATOR' in (t.solution or '')
    assert 'secret_string' in (t.solution or '')

