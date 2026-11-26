"""test_1713_prompt_separates_typeerror_from_bad_hash — wyodrębnione z tests/test_shard09_f0418_hash_diagnosis.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'py-u-eq-bez-hash'


def test_prompt_separates_typeerror_from_bad_hash():
    assert 'TypeError' in (get_task(KEY).prompt or '')

