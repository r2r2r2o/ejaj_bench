"""test_1078_0062_bit_results_are_bound_to_labels — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0062_bit_results_are_bound_to_labels():
    task = get_task('log-bitowe-maska')
    assert _evaluate(task, 'and: 2, or: 13, xor: 15, shl: 22.')[0] == 0.5
    assert _evaluate(task, task.solution)[0] == 1

