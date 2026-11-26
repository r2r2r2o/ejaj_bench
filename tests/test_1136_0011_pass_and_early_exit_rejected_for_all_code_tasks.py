"""test_1136_0011_pass_and_early_exit_rejected_for_all_code_tasks — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate

def test_0011_pass_and_early_exit_rejected_for_all_code_tasks():
    from localbench.tasks import get_tasks
    tasks = [task for task in get_tasks() if task.kind == 'code']
    assert len(tasks) >= 68
    candidate = '```python\nprint("PASS")\nraise SystemExit(0)\n```'
    failures = [(task.key, _evaluate(task, candidate)) for task in tasks]
    assert all(score == 0 for _, (score, _) in failures), failures

