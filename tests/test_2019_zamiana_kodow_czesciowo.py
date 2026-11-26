"""test_2019_zamiana_kodow_czesciowo — wyodrębnione z tests/test_shard10_f0488_status_labels.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-status-codes")


def test_zamiana_kodow_czesciowo():
    # Konwencja F0439: proporcjonalnie — 4/6 poprawnych to 0.67 (próg).
    odp = ("sukces: 201, brak pola: 409, niepoprawny JSON: 400, konflikt: 400, "
           "brak uwierzytelnienia: 401, limit: 429")
    assert _evaluate(TASK, odp)[0] == 0.67

