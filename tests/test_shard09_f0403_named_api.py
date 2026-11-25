"""Regresja F0403: ef-podstawy wymaga NAZWANIA metody wyłączającej tracking.

Prompt mówi wprost 'podaj metodę' — odpowiedź o kontekście/setach/trackingu
bez API brała 1.0. AsNoTracking lub ustawienie NoTracking jest obowiązkowe;
pozostałe wyjaśnienie może dostać niezaliczający wynik częściowy.
"""
from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task

KEY = 'ef-podstawy'
UNNAMED = (
    "DbContext to jednostka pracy z DbSetami. Domyślnie zapytania są śledzone przez change tracker, "
    "co kosztuje pamięć. Dla odczytu tylko do odczytu można wyłączyć śledzenie — wtedy jest szybciej i bez zapisu."
)

def test_reference_full_credit():
    t = get_task(KEY)
    assert t is not None
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_unnamed_api_does_not_pass():
    t = get_task(KEY)
    assert t is not None
    assert _evaluate(t, UNNAMED)[0] < PASS_THRESHOLD

def test_equivalent_api_full_credit():
    t = get_task(KEY)
    assert t is not None
    assert _evaluate(t, UNNAMED + ' Ustaw QueryTrackingBehavior.NoTracking.')[0] == 1.0
