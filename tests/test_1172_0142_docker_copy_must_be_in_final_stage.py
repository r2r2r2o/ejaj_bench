"""test_1172_0142_docker_copy_must_be_in_final_stage — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0142_docker_copy_must_be_in_final_stage():
    task = get_task('dockerfile-multistage')
    bad = task.solution.replace('USER node', 'FROM node:20-slim\nUSER node')
    assert _evaluate(task, bad)[0] < 2/3

