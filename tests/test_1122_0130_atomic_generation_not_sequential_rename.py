"""test_1122_0130_atomic_generation_not_sequential_rename — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0130_atomic_generation_not_sequential_rename():
    task = get_task('kod-u-atomowy-zapis-wielu-plikow')
    assert 'nie jest atomowa jako całość' in task.solution
    assert 'współpracujących czytelnikach' in task.solution
    assert 'manifest' in task.solution and 'fsync' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

