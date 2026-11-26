"""test_1084_0069_0071_0073_corrected_references — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', ['fil-h-rozum-kant', 'fil-v-kwant-istnienie',
                                 'fil-v-problem-zla', 'fil-v-wolna-wola'])
def test_0069_0071_0073_corrected_references(key):
    task = get_task(key)
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < 0.5

