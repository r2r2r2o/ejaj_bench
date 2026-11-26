"""test_1165_0142_dockerfile_references_existing_stage_and_final_nonroot — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0142_dockerfile_references_existing_stage_and_final_nonroot():
    task = get_task('dockerfile-multistage')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.solution.replace('--from=builder', '--from=nieistniejacy'))[0] < 2/3
    assert _evaluate(task, task.solution.replace('USER node', 'USER root:root'))[0] < 2/3
    assert _evaluate(task, task.solution.replace('USER node', 'USER node\nUSER 0:0'))[0] < 2/3
    assert _evaluate(task, task.solution.replace('--from=builder', '--from=0'))[0] == 1

