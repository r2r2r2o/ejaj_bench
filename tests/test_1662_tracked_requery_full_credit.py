"""test_1662_tracked_requery_full_credit — wyodrębnione z tests/test_shard09_f0404_requery_remedy.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-pulapka-tracking-zapis'


REQUERY = ("Usuń AsNoTracking ze ścieżki zapisu: pobierz encję zwykłym śledzonym zapytaniem, zmień pola "
           "i wywołaj SaveChanges — ChangeTracker wykryje zmiany.")


def test_tracked_requery_full_credit():
    assert _evaluate(get_task(KEY), REQUERY)[0] == 1.0

