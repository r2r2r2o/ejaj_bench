"""test_2033_parametr_w_odpowiedzi_nie_liczy_sie_jako_wejscie — wyodrębnione z tests/test_shard10_f0490_pagination_params.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-paginacja")


assert TASK is not None


def test_parametr_w_odpowiedzi_nie_liczy_sie_jako_wejscie():
    odp = ("Paginacja kursorowa zapobiega duplikatom. Parametr: `limit`. "
           "W odpowiedzi zwróć pola `items` i `next_cursor`.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

