"""test_2035_kontrakt_klient_serwer_bez_etykiet_przechodzi — wyodrębnione z tests/test_shard10_f0490_pagination_params.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-paginacja")


assert TASK is not None


def test_kontrakt_klient_serwer_bez_etykiet_przechodzi():
    odp = ("Keyset zapobiega duplikatom przy zmianach danych. "
           "Klient przesyła pageSize i after, a serwer zwraca nextCursor.")
    assert _evaluate(TASK, odp)[0] == 1.0

