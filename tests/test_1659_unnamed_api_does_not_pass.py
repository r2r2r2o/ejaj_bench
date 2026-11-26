"""test_1659_unnamed_api_does_not_pass — wyodrębnione z tests/test_shard09_f0403_named_api.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-podstawy'


UNNAMED = (
    "DbContext to jednostka pracy z DbSetami. Domyślnie zapytania są śledzone przez change tracker, "
    "co kosztuje pamięć. Dla odczytu tylko do odczytu można wyłączyć śledzenie — wtedy jest szybciej i bez zapisu."
)


def test_unnamed_api_does_not_pass():
    t = get_task(KEY)
    assert t is not None
    assert _evaluate(t, UNNAMED)[0] < PASS_THRESHOLD

