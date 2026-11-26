"""test_1083_0060_sorites_unrestricted_tolerance — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0060_sorites_unrestricted_tolerance():
    task = get_task('log-paradoks-stos')
    assert 'bezwarunkowe założenie' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    task = get_task('fil-u-paradoks-postepu')
    assert 'alternatywa klasyczna' in task.solution
    assert 'superwaluacjonizm' in task.solution
    assert _evaluate(task, task.solution)[0] == 1

