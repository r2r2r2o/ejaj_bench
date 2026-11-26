"""test_1063_0047_conformed_dimension_does_not_require_same_fact_grain — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0047_conformed_dimension_does_not_require_same_fact_grain():
    task = get_task('hurtownia-u-konformowanie-wymiarow')
    assert 'różne ziarna' in task.solution
    assert _evaluate(task, task.solution)[0] == 1

