"""test_2029_query_string_przechodzi — wyodrębnione z tests/test_shard10_f0490_pagination_params.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-paginacja")


assert TASK is not None


def test_query_string_przechodzi():
    odp = ("Paginacja kursorowa (keyset) — offset daje duplikaty i pominięcia. "
           "Żądanie: GET /items?limit=50&cursor=abc; odpowiedź zawiera next_cursor.")
    assert _evaluate(TASK, odp)[0] == 1.0

