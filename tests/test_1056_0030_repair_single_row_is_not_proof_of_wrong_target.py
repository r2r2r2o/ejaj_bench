"""test_1056_0030_repair_single_row_is_not_proof_of_wrong_target — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0030_repair_single_row_is_not_proof_of_wrong_target():
    task = get_task('bledy-v-komenda-na-zlym-obiekcie')
    assert 'nie wynika' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    alternative = ('Jeden rekord mógł być właściwym celem; skrypt zmienił alert, '
                   'ale nie naprawił dane. Sprawdź warunek i liczbę rekordów, '
                   'wykonaj dry-run, przygotuj kopię i sprawdź efekt.')
    assert _evaluate(task, alternative)[0] == 1

