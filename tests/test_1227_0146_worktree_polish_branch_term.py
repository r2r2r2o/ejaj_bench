"""test_1227_0146_worktree_polish_branch_term — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0146_worktree_polish_branch_term():
    task = get_task('git-worktree')
    answer = ('git worktree add ../hotfix hotfix. Domyślnie tej samej gałęzi nie wolno '
              'wybrać w dwóch katalogach roboczych jednocześnie.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

