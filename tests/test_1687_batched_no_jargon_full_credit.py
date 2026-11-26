"""test_1687_batched_no_jargon_full_credit — wyodrębnione z tests/test_shard09_f0411_batch_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-u-async-w-petli'


BATCHED = ("Zbierz klucze z listy i pobierz encje jednym zapytaniem (Contains, WHERE IN), potem dopasuj w pamięci "
           "zachowując kolejność, powtórzenia i brakujące klucze. Liczba zapytań spada do jednego.")


def test_batched_no_jargon_full_credit():
    assert _evaluate(get_task(KEY), BATCHED)[0] == 1.0

