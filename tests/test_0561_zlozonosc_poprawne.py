"""test_0561_zlozonosc_poprawne — wyodrębnione z tests/test_integracja_review.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, text):
    return _evaluate(get_task(key), text)[0]


@pytest.mark.parametrize('answer', [
    'a: O(1), b: O(log(n)), c: O(n)',
    'a: O(1), b: O(log_2(n)), c: O(n)',
    'a: O(1), b: O(log₂ n), c: O(n)',
])
def test_zlozonosc_poprawne(answer):
    assert score('ds-zlozonosc-operacji', answer) == 1

