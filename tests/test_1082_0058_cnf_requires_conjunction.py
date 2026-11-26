"""test_1082_0058_cnf_requires_conjunction — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0058_cnf_requires_conjunction():
    task = get_task('log-cnf')
    assert _evaluate(task, 'CNF: (¬A ∨ B) ∨ (¬B ∨ C).')[0] == 0
    assert _evaluate(task, 'CNF: (B ∨ ¬A) ∧ (C ∨ ¬B).')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1

