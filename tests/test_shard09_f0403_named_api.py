"""Regresja F0403: ef-podstawy wymaga NAZWANIA metody wyłączającej tracking.

Prompt mówi wprost 'podaj metodę' — odpowiedź o kontekście/setach/trackingu
bez API brała 1.0. Po fixie: 5. grupa (AsNoTracking lub równoważnik:
AsNoTrackingWithIdentityResolution / QueryTrackingBehavior).
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-podstawy'
UNNAMED = (
    "DbContext to jednostka pracy z DbSetami. Domyślnie zapytania są śledzone przez change tracker, "
    "co kosztuje pamięć. Dla odczytu tylko do odczytu można wyłączyć śledzenie — wtedy jest szybciej i bez zapisu."
)

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_unnamed_api_loses_group():
    assert _evaluate(get_task(KEY), UNNAMED)[0] == 0.8

def test_equivalent_api_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, UNNAMED + ' Ustaw QueryTrackingBehavior.NoTracking.')[0] == 1.0
