"""test_0533_dotnet_reference_uses_value_semantics_and_allocation_is_conditional — wyodrębnione z tests/test_bielik_checkpoint_graders.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task
from localbench.quality import _evaluate

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


def test_dotnet_reference_uses_value_semantics_and_allocation_is_conditional():
    key = 'cs-dotnet-pojecia'
    task = get_task(key)
    assert task is not None and task.solution
    assert len(task.solution.splitlines()) == 3
    assert 'typ wartościowy' in task.solution and 'typ referencyjny' in task.solution
    assert 'zawsze alokuje' not in task.solution and 'trzymany na stosie' not in task.solution
    assert grade(key, task.solution) == 1.0
    wrong = task.solution + ' Task zawsze alokuje, a struct zawsze jest na stosie.'
    assert grade(key, wrong) < PASS_THRESHOLD

