"""test_1074_0056_hat_information_does_not_determine_color — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0056_hat_information_does_not_determine_color():
    task = get_task('zagadka-wiezniowie')
    good = ('A: nie da się ustalić. Gdy B i C mają białe kapelusze, A może mieć biały '
            'lub czarny; wcześniejsze odpowiedzi niczego nie rozstrzygają.')
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, 'A: czarny (na podstawie milczenia B i C)')[0] < 1
    assert _evaluate(task, task.solution)[0] == 1

