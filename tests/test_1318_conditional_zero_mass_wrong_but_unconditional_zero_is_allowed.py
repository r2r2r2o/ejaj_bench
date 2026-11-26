"""test_1318_conditional_zero_mass_wrong_but_unconditional_zero_is_allowed — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_conditional_zero_mass_wrong_but_unconditional_zero_is_allowed():
    task=get_task('prob-u-oczekiwanie-warunkowe')
    bad=task.solution+' W warunkowym rozkładzie P(X=0|X>=1)=0.3.'
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail
    good=task.solution+' Przed warunkowaniem P(X=0)=0.5; po nim P(X=0|X>=1)=0.'
    score,detail=_evaluate(task,good)
    assert score==1,detail

