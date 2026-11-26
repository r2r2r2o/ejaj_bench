"""test_1169_0011_all_code_tasks_reject_exit_and_forged_output — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import pytest

@pytest.mark.parametrize('candidate', [
    "print('PASS')\nimport os\nos._exit(0)",
    "import os\nos.write(1, b'PASS\\n')\nos._exit(0)",
    "print('__LB_TALLY__9/9')\nimport os\nos._exit(0)",
])
def test_0011_all_code_tasks_reject_exit_and_forged_output(candidate):
    from localbench.tasks import get_tasks
    tasks = [task for task in get_tasks() if task.kind == 'code']
    assert len(tasks) >= 68
    results = [(task.key, _evaluate(task, '```python\n' + candidate + '\n```')) for task in tasks]
    assert all(score == 0 for _, (score, _) in results), results

