"""test_1278_conditional_distribution_binds_values_to_outcomes — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_conditional_distribution_binds_values_to_outcomes():
    task=get_task('prob-u-oczekiwanie-warunkowe')
    a='Warunkowanie: P(1)=0,4 oraz P(2)=0,6. E=1,4.'
    score,detail=_evaluate(task,a)
    assert score<1, detail

