"""test_2027_bez_parametrow_nie_przechodzi — wyodrębnione z tests/test_shard10_f0490_pagination_params.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-paginacja")


assert TASK is not None


def test_bez_parametrow_nie_przechodzi():
    odp = ("Użyj paginacji kursorowej (keyset): zamiast offset stosuj kursor oparty na kluczu "
           "sortowania, bo offset przy zmieniających się danych powoduje duplikaty i pominięcia. "
           "W odpowiedzi zwróć pole next_cursor (null na końcu).")
    assert _evaluate(TASK, odp)[0] < 2 / 3

