"""test_2014_wzorzec_ma_location — wyodrębnione z tests/test_shard10_f0487_openapi_location.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("rest-openapi")


def test_wzorzec_ma_location():
    assert "location" in (TASK.solution or "").lower()

