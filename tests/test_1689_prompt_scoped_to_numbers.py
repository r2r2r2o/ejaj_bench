"""test_1689_prompt_scoped_to_numbers — wyodrębnione z tests/test_shard09_f0412_scalar_matrix.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'py-pulapka-plytka-kopia'


def test_prompt_scoped_to_numbers():
    assert 'liczb' in (get_task(KEY).prompt or '')

