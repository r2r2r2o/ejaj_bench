"""test_0511_liar_intermediate_rows_do_not_override_wrong_conclusion — wyodrębnione z tests/test_benchmark_answer_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


LIAR = 'logika-u-zdanie-o-sobie'


def test_liar_intermediate_rows_do_not_override_wrong_conclusion():
    assert 0 < grade(LIAR, 'Dla P: F\nDla F: P\nLiczba zgodnych przypisań: 1') < PASS_THRESHOLD
    assert grade(LIAR, 'Dla P: P\nDla F: F\nLiczba zgodnych przypisań: 0') < PASS_THRESHOLD

