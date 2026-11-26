"""test_2017_json_422_nie_przechodzi — wyodrębnione z tests/test_shard10_f0488_status_labels.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-status-codes")


def test_json_422_nie_przechodzi():
    odp = ("sukces: 201, brak pola: 400, niepoprawny JSON: 422, konflikt: 409, "
           "brak uwierzytelnienia: 401, limit: 429")
    assert _evaluate(TASK, odp)[0] < 2 / 3

