"""test_2032_nazwy_inne_niz_we_wzorcu_przechodza — wyodrębnione z tests/test_shard10_f0490_pagination_params.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-paginacja")


assert TASK is not None


def test_nazwy_inne_niz_we_wzorcu_przechodza():
    odp = ("Paginacja kursorowa zapobiega pominięciom. "
           "Parametry zapytania to pageSize oraz after; w odpowiedzi zwróć pole continuation.")
    assert _evaluate(TASK, odp)[0] == 1.0

