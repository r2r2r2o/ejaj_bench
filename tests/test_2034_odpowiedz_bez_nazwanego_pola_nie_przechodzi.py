"""test_2034_odpowiedz_bez_nazwanego_pola_nie_przechodzi — wyodrębnione z tests/test_shard10_f0490_pagination_params.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-paginacja")


assert TASK is not None


def test_odpowiedz_bez_nazwanego_pola_nie_przechodzi():
    odp = ("Paginacja kursorowa zapobiega pominięciom. "
           "Parametry: limit i cursor. Zwróć pole w odpowiedzi.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

