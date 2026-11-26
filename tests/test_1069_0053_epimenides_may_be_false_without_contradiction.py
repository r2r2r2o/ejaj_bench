"""test_1069_0053_epimenides_may_be_false_without_contradiction — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0053_epimenides_may_be_false_without_contradiction():
    task = get_task('logika-paradoks')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'Paradoks Epimenidesa może być fałszywy: nie wszyscy Kreteńczycy zawsze kłamią.')[0] == 1
    assert _evaluate(task, 'To na pewno samosprzeczny paradoks kłamcy.')[0] < 1

