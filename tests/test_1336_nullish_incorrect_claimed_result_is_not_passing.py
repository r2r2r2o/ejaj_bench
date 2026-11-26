"""test_1336_nullish_incorrect_claimed_result_is_not_passing — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


@pytest.mark.parametrize('answer', [
    '?? tylko dla null i undefined; || dla wartości falsy. false ?? 3 daje 3, false || 3 daje false.',
    "?? wybiera prawą stronę dla null i undefined, || dla falsy. 0 ?? 5 = 5; 0 || 5 = 0.",
])
def test_nullish_incorrect_claimed_result_is_not_passing(answer):
    assert score('js-nullish',answer) < PASS_THRESHOLD

