"""Regresja F0404: tracked requery to pełne lekarstwo (ef-pulapka-tracking-zapis).

Ponowne pobranie śledzoną ścieżką + zmiana pól + SaveChanges nie wymaga
Update/Attach — po fixie grupa remediów ma własne predykaty dla wariantu
requery (0.75 → 1.0); wariant Update/Attach bez zmian.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-pulapka-tracking-zapis'
REQUERY = ("Usuń AsNoTracking ze ścieżki zapisu: pobierz encję zwykłym śledzonym zapytaniem, zmień pola "
           "i wywołaj SaveChanges — ChangeTracker wykryje zmiany.")
UPDATE_ROUTE = ('AsNoTracking daje nieśledzone obiekty, ChangeTracker nic nie widzi. '
                'Użyj context.Update(entity) przed SaveChanges.')

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_tracked_requery_full_credit():
    assert _evaluate(get_task(KEY), REQUERY)[0] == 1.0

def test_update_route_full_credit():
    assert _evaluate(get_task(KEY), UPDATE_ROUTE)[0] == 1.0
