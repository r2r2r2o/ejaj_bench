"""test_1663_update_route_full_credit — wyodrębnione z tests/test_shard09_f0404_requery_remedy.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-pulapka-tracking-zapis'


UPDATE_ROUTE = ('AsNoTracking daje nieśledzone obiekty, ChangeTracker nic nie widzi. '
                'Użyj context.Update(entity) przed SaveChanges.')


def test_update_route_full_credit():
    assert _evaluate(get_task(KEY), UPDATE_ROUTE)[0] == 1.0

