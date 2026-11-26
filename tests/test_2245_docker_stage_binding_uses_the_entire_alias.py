"""test_2245_docker_stage_binding_uses_the_entire_alias — wyodrębnione z tests/test_shard_recheck_correctness.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('bad_source', ['dependencies_extra', 'dependencies-extra'])
def test_docker_stage_binding_uses_the_entire_alias(bad_source):
    task = get_task('dockerfile')
    assert task is not None and task.solution and task.evaluator
    valid = task.solution.replace('AS build', 'AS dependencies').replace('--from=build', '--from=dependencies')
    assert task.evaluator(valid, '')[0] == 1.0
    wrong = valid.replace('--from=dependencies', '--from=' + bad_source)
    assert task.evaluator(wrong, '')[0] < PASS_THRESHOLD

