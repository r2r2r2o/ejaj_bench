"""test_1641_empty_state_alone_collapses — wyodrębnione z tests/test_shard09_f0398_plan_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'terraform-h-plan-nie-zmienia'


def test_empty_state_alone_collapses():
    t = get_task(KEY)
    ans = 'Stan jest pusty, więc terraform nie wie o zasobach i nie widzi zmian.'
    assert _evaluate(t, ans)[0] == 0.25

