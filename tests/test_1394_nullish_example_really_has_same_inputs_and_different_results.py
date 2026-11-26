"""test_1394_nullish_example_really_has_same_inputs_and_different_results — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('pair', ["0 ?? 0 = 0, 0 || 0 = 0", "' ' ?? 5 = ' ', ' ' || 5 = ' '", '0 ?? 5 = 0, false || 5 = 5'])
def test_nullish_example_really_has_same_inputs_and_different_results(pair):
    answer='?? dla null i undefined, || dla falsy. ' + pair
    score,detail=_evaluate(get_task('js-nullish'),answer)
    assert score < PASS_THRESHOLD, detail

