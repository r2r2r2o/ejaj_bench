"""Statyczna ocena i świadek probabilistyczny, bez usług Azure i PowerShell."""
import json
from pathlib import Path
from fractions import Fraction
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0079_f0085_original_references.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_original_and_reference(case):
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]<2/3
    assert _evaluate(t,t.solution)[0]==1

def test_twenty_heads_has_small_fair_probability():
    assert Fraction(1,2)**20==Fraction(1,1048576)
