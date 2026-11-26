"""test_1160_0017_fraction_final_answer_beats_prior_mention — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,fraction,wrong', [
    ('mat-prawd-karty', '11/26', '1/3'),
    ('stat-rozklad-dwumianowy', '1/4', '1/3'),
    ('prob-kostka-suma', '1/6', '1/4'),
    ('prob-drzewo', '2/3', '1/3'),
])
def test_0017_fraction_final_answer_beats_prior_mention(key, fraction, wrong):
    task = get_task(key)
    assert _evaluate(task, f'Początkowo {fraction}. Wynik: {wrong}.')[0] == 0
    assert _evaluate(task, f'Początkowo {wrong}. Wynik: {fraction}.')[0] == 1
    assert _evaluate(task, f'Wynik: nie {fraction}, lecz {wrong}.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1

