"""test_0562_zlozonosc_bledne — wyodrębnione z tests/test_integracja_review.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, text):
    return _evaluate(get_task(key), text)[0]


@pytest.mark.parametrize('answer', [
    'a: O(1), b: O(1/log n), c: O(n)',
    'a: O(log n), b: O(1), c: O(n)',
    'a: O(1), b: O(log log n), c: O(n)',
    'a: O(1), b: O(log n), b: O(1), c: O(n)',
])
def test_zlozonosc_bledne(answer):
    assert score('ds-zlozonosc-operacji', answer) == 0

