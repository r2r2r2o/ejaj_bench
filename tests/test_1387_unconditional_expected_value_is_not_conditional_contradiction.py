"""test_1387_unconditional_expected_value_is_not_conditional_contradiction — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_unconditional_expected_value_is_not_conditional_contradiction():
    text='Warunkowanie zmienia rozkład. P(1)=0.6; P(2)=0.4. E=1.4, a E[X]=0.7.'
    score,detail=_evaluate(get_task('prob-u-oczekiwanie-warunkowe'),text)
    assert score==1,detail

