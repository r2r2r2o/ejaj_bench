"""test_1214_0179_distinct_transitive_relations_composition — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0179_distinct_transitive_relations_composition():
    task = get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')
    R, S = {(0, 0), (1, 2)}, {(0, 1), (2, 2)}
    def transitive(rel):
        return all((a, d) in rel for a, b in rel for c, d in rel if b == c)
    composed = {(a, d) for a, b in R for c, d in S if b == c}
    assert transitive(R) and transitive(S) and not transitive(composed)
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'Złożenie dwóch różnych relacji przechodnich nie musi być przechodnie' in task.solution

