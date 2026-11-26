"""test_2246_docker_can_use_a_declared_hyphenated_alias — wyodrębnione z tests/test_shard_recheck_correctness.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_docker_can_use_a_declared_hyphenated_alias():
    task = get_task('dockerfile')
    assert task is not None and task.solution and task.evaluator
    valid = task.solution.replace('AS build', 'AS build-deps').replace('--from=build', '--from=build-deps')
    assert task.evaluator(valid, '')[0] == 1.0

