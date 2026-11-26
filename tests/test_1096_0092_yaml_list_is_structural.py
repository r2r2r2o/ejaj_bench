"""test_1096_0092_yaml_list_is_structural — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0092_yaml_list_is_structural():
    task = get_task('yaml-podstawy')
    typ = 'TYP: 123 to liczba całkowita, a "123" to napis.\n'
    assert _evaluate(task, typ + 'LISTA: - a, - b, - c')[0] == 0
    assert _evaluate(task, typ + 'LISTA: [a, b, c]')[0] == 1
    assert _evaluate(task, typ + 'LISTA:\n- a\n- b\n- c')[0] == 1
    assert _evaluate(task, typ + 'LISTA: [a, b, c, d]')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1

