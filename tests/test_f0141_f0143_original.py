"""Statyczna ocena wzorców; bez uruchamiania kontenera Docker."""
import json
from fractions import Fraction
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0141_f0143_original.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_original_contradiction(case):
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

def test_f0141_conversion_rate():
    assert Fraction(110,1200)<Fraction(100,1000)

def test_correct_explicit_negation_is_not_banned():
    t=get_task('dane-u-kpi-nie-monotoniczne')
    sentence=' Iloraz nie rośnie, gdy mianownik rośnie przy słabszym wzroście licznika.'
    assert _evaluate(t,t.solution+sentence)[0]==1
