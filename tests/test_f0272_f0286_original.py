"""Statyczne regresje: brak uruchomienia usług SOAP/WebForms i treningu ML."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0272_f0286_original.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_original_and_reference(case):
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]<2/3
    assert _evaluate(t,t.solution)[0]>=2/3

def test_fraud_confusion_matrix():
    tp,fp,fn,tn=100,100,0,9800
    assert (tp+tn)/(tp+fp+fn+tn)==.99
    assert tp/(tp+fn)==1 and tp/(tp+fp)==.5

@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_prompt_and_reference_quality(case):
    t=get_task(case['key'])
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

def test_rpc_literal_not_encoded_and_prompt_names_two_axes():
    t=get_task('soap-pulapka-document-literal')
    assert 'rpc/literal' in t.solution and 'niezależną oś' in t.prompt

def test_soap_rest_requires_more_than_mentioning_rest():
    t=get_task('soap-podstawy')
    answer='Komunikat SOAP to Envelope w XML, opcjonalny Header i obowiązkowy Body, w którym może być Fault. Typowym transportem jest HTTP/HTTPS. REST.'
    assert _evaluate(t,answer)[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
