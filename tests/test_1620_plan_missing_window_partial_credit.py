"""test_1620_plan_missing_window_partial_credit — wyodrębnione z tests/test_shard09_f0394_terraform_prose.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_plan_missing_window_partial_credit():
    t = get_task('tf-plan-review')
    assert _evaluate(t, 'Replace oznacza utratę danych i downtime. Zrób snapshot przed.')[0] == 0.67

