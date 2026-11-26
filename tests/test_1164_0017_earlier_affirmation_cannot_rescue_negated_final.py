"""test_1164_0017_earlier_affirmation_cannot_rescue_negated_final — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,number,wrong', [
    ('basic-dodawanie', 43, 44),
    ('mat-procent-odwrotny', 80, 75),
])
def test_0017_earlier_affirmation_cannot_rescue_negated_final(key, number, wrong):
    task = get_task(key)
    assert _evaluate(task, f'Wstępnie {number}. Wynik: nie {number}, lecz {wrong}.')[0] == 0
    assert _evaluate(task, f'Wstępnie {wrong}. Wynik: nie {wrong}, lecz {number}.')[0] >= 0.75
    assert _evaluate(task, task.solution)[0] == 1

