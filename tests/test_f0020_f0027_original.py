import json
from fractions import Fraction
from itertools import product
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

CASES=json.loads((Path(__file__).parent/'f0020_f0027_original.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_original_active_evaluator(case):
    task=get_task(case['key'])
    good=case['label'] in ('correct-concise','correct-requested')
    assert (_evaluate(task,case['answer'])[0]>=2/3)==good
    assert _evaluate(task,task.solution)[0]==1
    assert _evaluate(task,task.prompt)[0]<2/3

def test_independent_exact_math():
    assert Fraction(3*2+4*3+5*5,2+3+5)==Fraction(43,10)
    assert sum(a+b==7 for a,b in product(range(1,7),repeat=2))==6
    assert Fraction(6,36)==Fraction(1,6)
    assert 6*2**3==48
    assert int('101101',2)==45 and int('ff',16)==255
    assert 2*4+3==11 and 4-3==1
    assert 2*3**2-12*3+10==-8 and Fraction(12,2)==6
    assert -3**2==-9 and (-3)**2==9
    assert (100+7)//8==13
    loss=Fraction(1000)-Fraction(1000)*Fraction(390,410)
    assert round(float(loss),2)==48.78 and round(float(loss/1000*100),2)==4.88
