"""test_0527_stairs_only_requires_the_requested_count — wyodrębnione z tests/test_bielik_checkpoint_graders.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


def test_stairs_only_requires_the_requested_count():
    key = 'edge-schody'
    assert grade(key, 'Kondygnacje: 4') == 1.0
    assert grade(key, 'Kondygnacje: 3') == 0.0
    assert grade(key, 'Kondygnacje: 4,5') == 0.0
    assert grade(key, 'Kondygnacje: 4\nKondygnacje: 3') == 0.0

