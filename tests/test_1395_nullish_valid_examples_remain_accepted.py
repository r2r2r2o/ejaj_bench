"""test_1395_nullish_valid_examples_remain_accepted — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('pair', ["0 ?? 5 = 0, 0 || 5 = 5", "false ?? 3 daje false, false || 3 daje 3", "'' ?? 'x' = '', '' || 'x' = 'x'"])
def test_nullish_valid_examples_remain_accepted(pair):
    answer='?? dla null i undefined, || dla falsy. ' + pair
    score,detail=_evaluate(get_task('js-nullish'),answer)
    assert score==1,detail

