"""test_0982_discount_submission_must_detect_a_mutation — wyodrębnione z tests/test_main_executable_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_discount_submission_must_detect_a_mutation():
    task = get_task('kod-test-jednostkowy')
    assert task is not None
    answer = '\n'.join(f'def test_{i}(): assert discount(100, False) is not None' for i in range(4))
    score, detail = _evaluate(task, answer)
    assert score == 0.0
    assert 'nie wykrywają zepsutej implementacji' in detail

