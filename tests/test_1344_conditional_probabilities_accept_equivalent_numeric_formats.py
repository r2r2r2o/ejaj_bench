"""test_1344_conditional_probabilities_accept_equivalent_numeric_formats — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


@pytest.mark.parametrize('a,b', [('0,6','0,4'),('.6','.4'),('3/5','2/5'),('60%','40%'),('0,3/0,5','0,2/0,5')])
def test_conditional_probabilities_accept_equivalent_numeric_formats(a,b):
    answer=f'Warunkowanie zmienia rozkład: P(X=1 | X>=1)={a}; P(X=2 | X>=1)={b}. E=1,4.'
    assert score('prob-u-oczekiwanie-warunkowe',answer)==1

