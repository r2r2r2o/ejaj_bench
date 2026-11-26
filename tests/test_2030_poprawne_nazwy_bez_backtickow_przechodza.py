"""test_2030_poprawne_nazwy_bez_backtickow_przechodza — wyodrębnione z tests/test_shard10_f0490_pagination_params.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-paginacja")


assert TASK is not None


def test_poprawne_nazwy_bez_backtickow_przechodza():
    odp = ("Użyj paginacji kursorowej, aby uniknąć duplikatów. "
           "Parametry zapytania: limit i cursor. Pole w odpowiedzi: next_cursor.")
    assert _evaluate(TASK, odp)[0] == 1.0

