"""test_2056_wzorzec_rozdziela_warstwy — wyodrębnione z tests/test_shard10_f0495_empty_200.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("rest-h-kod-204-a-200")


def test_wzorzec_rozdziela_warstwy():
    sol = (TASK.solution or "").lower()
    assert "dozwolony" in sol and "kontrakcie aplikacji" in sol
    assert "skutku" in sol

