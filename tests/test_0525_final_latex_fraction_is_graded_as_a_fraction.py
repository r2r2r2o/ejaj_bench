"""test_0525_final_latex_fraction_is_graded_as_a_fraction — wyodrębnione z tests/test_bielik_checkpoint_graders.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


@pytest.mark.parametrize(('key', 'fraction', 'wrong'), [
    ('prob-sum-2-kostki', r'\frac{5}{36}', r'\frac{5}{30}'),
    ('stat-rozklad-dwumianowy', r'\frac{1}{4}', r'\frac{1}{40}'),
])
def test_final_latex_fraction_is_graded_as_a_fraction(key, fraction, wrong):
    calculation = rf'W obliczeniach wyszło {fraction}.'
    for make_answer in (
        lambda value: rf'{calculation} Odpowiedź: \({value}\).',
        lambda value: f'{calculation}\n**Ostateczna odpowiedź**\n' + rf'\[\boxed{{{value}}}\]',
    ):
        assert grade(key, make_answer(fraction)) == 1.0
        assert grade(key, make_answer(wrong)) == 0.0
    assert grade(key, rf'Odpowiedź: nie {fraction}, lecz {wrong}.') == 0.0

