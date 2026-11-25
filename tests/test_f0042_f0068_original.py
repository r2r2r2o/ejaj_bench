"""Odtworzono oryginalne próbki; GCP jest oceniane statycznie, bez usług."""
import json
from fractions import Fraction
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

CASES=json.loads((Path(__file__).parent/'f0042_f0068_original.json').read_text())
BAD={'missing-permission','project-wide-role','no-revocation','missing-resource-role','wrong-percent','superset','wrong-disjunction','missing-minus-one','wrong-consequent'}

@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_original_cases(case):
    task=get_task(case['key'])
    assert (_evaluate(task,case['answer'])[0]>=2/3)==(case['label'] not in BAD)
    assert _evaluate(task,task.solution)[0]==1
    assert _evaluate(task,task.prompt)[0]<2/3

def test_bayesian_probability():
    prevalence=Fraction(1,100);sensitivity=Fraction(99,100);specificity=Fraction(95,100)
    value=prevalence*sensitivity/(prevalence*sensitivity+(1-prevalence)*(1-specificity))
    assert value==Fraction(1,6) and round(float(value)*100,1)==16.7

def test_original_water_jug_sequence():
    five=three=0
    five=5
    transfer=min(five,3-three);five-=transfer;three+=transfer
    three=0
    transfer=min(five,3-three);five-=transfer;three+=transfer
    five=5
    transfer=min(five,3-three);five-=transfer;three+=transfer
    assert (five,three)==(4,3)

def test_logic_examples_independent():
    assert 2**3-1==7 and 2**4-1==15
    # 6 nie jest podzielne przez 4; 6 jest podzielne przez 2: występuje kontrprzykład.
    assert 6%4!=0 and 6%2==0
