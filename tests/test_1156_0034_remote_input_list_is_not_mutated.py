"""test_1156_0034_remote_input_list_is_not_mutated — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0034_remote_input_list_is_not_mutated():
    task = get_task('debug-mutable-default')
    bad = 'def add_item(item, box=None):\n    if box is None: box = []\n    box.append(item)\n    return box'
    alternative = 'def add_item(item, box=None):\n    return ([] if box is None else box[:]) + [item]'
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, alternative)[0] == 1

