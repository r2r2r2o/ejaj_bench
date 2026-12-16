"""test_0562_zlozonosc_bledne — wyodrębnione z tests/test_integracja_review.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, text):
    return _evaluate(get_task(key), text)[0]


@pytest.mark.parametrize('answer,expected', [
    ('a: O(1), b: O(1/log n), c: O(n)', 2/3),
    ('a: O(log n), b: O(1), c: O(n)', 1/3),
    ('a: O(1), b: O(log log n), c: O(n)', 2/3),
    ('a: O(1), b: O(log n), b: O(1), c: O(n)', 2/3),
])
def test_zlozonosc_bledne(answer, expected):
    assert score('ds-zlozonosc-operacji', answer) == pytest.approx(expected)

