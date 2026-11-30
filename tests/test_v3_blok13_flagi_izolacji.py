"""B124: tylko prawdziwy bool potwierdza flagi; bez zmiany wyniku jakości."""
from copy import deepcopy
import pytest
from localbench.scoring import summarize


@pytest.mark.parametrize('value',[False,0,1,'false','true',None,[],{},[1],{'x':1}])
def test_niebinarna_lub_false_flaga_nie_jest_pozytywnym_potwierdzeniem(value):
    row={'key':'fake','domain':'wiedza','level':1,'score':.5,
         'context_cleared':value,'self_grade_gate_ok':value,'self_grade_context_cleared':value}
    before=deepcopy(row);s=summarize([row]);assert row==before
    assert s['pct']==50 and s['context_cleared_tasks']==0 and s['context_isolation_ok'] is False
    assert s['self_grade_gate_ok_tasks']==0 and s['self_grade_gate_ok_pct']==0
    assert s['self_grade_context_cleared_pct']==0


def test_tylko_true_i_error_bez_zmiany_mianownika():
    a={'key':'a','domain':'wiedza','level':1,'score':.75,
       'context_cleared':True,'self_grade_gate_ok':True,'self_grade_context_cleared':True}
    b={'key':'b','domain':'wiedza','level':1,'score':.25}
    c={**a,'key':'c','score':0,'error':True}
    s=summarize([a,b,c]);assert s['pct']==50 and s['answered_tasks']==2
    assert s['context_cleared_tasks']==1 and s['context_isolation_ok'] is False
    assert s['self_grade_gate_ok_tasks']==1 and s['self_grade_gate_ok_pct']==50
    assert s['self_grade_context_cleared_pct']==50
    assert summarize([a])['context_isolation_ok'] is True
    assert summarize([])['context_isolation_ok'] is False
