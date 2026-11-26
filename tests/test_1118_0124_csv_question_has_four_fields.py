"""test_1118_0124_csv_question_has_four_fields — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0124_csv_question_has_four_fields():
    task = get_task('csv-v-przecinek-w-polu')
    assert 'NIE ma 4 kolumn' not in task.prompt
    assert 'nie 4 kolumny' not in task.solution
    assert _evaluate(task, task.solution)[0] == 1

