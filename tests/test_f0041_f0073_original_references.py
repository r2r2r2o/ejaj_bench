"""Stare wzorce i poprawione odpowiedzi, bez testów Firestore i bez tezy o jedynej filozofii."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0041_f0073_original_references.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['key'])
def test_original_and_reference(case):
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

def test_epimenides_countermodel():
    # Jest co najmniej jeden prawdomówny Kreteńczyk; mówiący kłamie.
    cretans={'speaker':False,'other':True}
    all_always_lie=not any(cretans.values())
    assert all_always_lie is False and cretans['speaker'] is False
