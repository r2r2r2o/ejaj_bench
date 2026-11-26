"""test_1660_equivalent_api_full_credit — wyodrębnione z tests/test_shard09_f0403_named_api.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-podstawy'


UNNAMED = (
    "DbContext to jednostka pracy z DbSetami. Domyślnie zapytania są śledzone przez change tracker, "
    "co kosztuje pamięć. Dla odczytu tylko do odczytu można wyłączyć śledzenie — wtedy jest szybciej i bez zapisu."
)


def test_equivalent_api_full_credit():
    t = get_task(KEY)
    assert t is not None
    assert _evaluate(t, UNNAMED + ' Ustaw QueryTrackingBehavior.NoTracking.')[0] == 1.0

