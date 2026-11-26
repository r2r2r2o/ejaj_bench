"""test_1148_0002_ring_buffer_head_tail_convention — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0002_ring_buffer_head_tail_convention():
    task = get_task('ds-kolejka-cykliczna')
    assert (1-4) % 5 == 2
    assert _evaluate(task, 'Elementów: 2')[0] == 1
    assert _evaluate(task, 'Elementów: 3')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert 'następny element do odczytu' in task.prompt

