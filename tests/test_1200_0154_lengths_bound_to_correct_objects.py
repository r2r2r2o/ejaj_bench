"""test_1200_0154_lengths_bound_to_correct_objects — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0154_lengths_bound_to_correct_objects():
    task = get_task('wektory-h-rzut-a-dlugosc')
    assert _evaluate(task, 'Długość rzutu na oś X wynosi 3; długość samego wektora wynosi 5.')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    for wrong in ('Długość rzutu wynosi 5; długość wektora wynosi 3.',
                  'Długość rzutu wynosi 30; długość wektora wynosi 50.', task.prompt):
        assert _evaluate(task, wrong)[0] < 2/3

