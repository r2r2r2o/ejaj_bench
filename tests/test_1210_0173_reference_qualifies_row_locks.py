"""test_1210_0173_reference_qualifies_row_locks — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0173_reference_qualifies_row_locks():
    task = get_task('postgres-v-read-committed-i-niepowtarzalny-odczyt')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'nie chronią przed nowymi wierszami' in task.solution
    # Kontrmodel: blokada dotyczy istniejących wierszy, nie kolejnego INSERT.
    locked = {1: 100, 2: 50}
    first = sum(locked.values())
    committed = {**locked, 3: 25}
    assert (first, sum(committed.values())) == (150, 175)

