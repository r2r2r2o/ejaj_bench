"""test_1109_0116_java_parallel_encounter_order — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0116_java_parallel_encounter_order():
    task = get_task('java-u-rownolegly-strumien')
    assert 'toList() zachowuje encounter order' in task.solution
    assert 'domyślnie nie zachowuje' not in task.solution
    assert _evaluate(task, task.solution)[0] == 1

