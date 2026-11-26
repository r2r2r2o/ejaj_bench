"""test_1146_0017_rejected_fraction_is_not_accepted — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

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
def test_0017_rejected_fraction_is_not_accepted(key, fraction, wrong):
    task = get_task(key)
    spaced = fraction.replace('/', ' / ')
    assert _evaluate(task, f'Wynik: nie {spaced}, lecz {wrong}.')[0] == 0
    assert _evaluate(task, f'Nie {wrong}, lecz {spaced}.')[0] == 1
    assert _evaluate(task, f'{fraction} to błędny wynik, poprawna odpowiedź {wrong}.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1

