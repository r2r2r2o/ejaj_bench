"""test_2031_nazwy_uzyte_w_zadaniu_nie_sa_parametrami — wyodrębnione z tests/test_shard10_f0490_pagination_params.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-paginacja")


assert TASK is not None


def test_nazwy_uzyte_w_zadaniu_nie_sa_parametrami():
    odp = ("Użyj paginacji kursorowej (`GET`, `items`), aby uniknąć duplikatów. "
           "Pole w odpowiedzi: `next_cursor`.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

