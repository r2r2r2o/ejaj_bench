"""test_1088_0078_azure_rbac_is_additive_and_scoped — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0078_azure_rbac_is_additive_and_scoped():
    task = get_task('azure-h-rola-a-zakres')
    answer = ('Role są addytywne: dodanie Reader nie odbiera nic z Contributor na grupie zasobów. '
              'Przypisania dziedziczą się w dół; zakres grupy obejmuje VM. Contributor ma odczyt ARM. '
              'Sprawdź tenant, filtry, zmianę przypisań i deny assignment.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'każdym ogniwie' not in task.solution.lower()

