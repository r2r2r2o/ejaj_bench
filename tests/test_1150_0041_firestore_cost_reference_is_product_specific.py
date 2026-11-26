"""test_1150_0041_firestore_cost_reference_is_product_specific — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0041_firestore_cost_reference_is_product_specific():
    task = get_task('gcp-h-zapytanie-drogi')
    assert 'Firestore Standard' in task.prompt
    assert 'Query Explain' in task.solution and 'Brak wymaganego indeksu' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

