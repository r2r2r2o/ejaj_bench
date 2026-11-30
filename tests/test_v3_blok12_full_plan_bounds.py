"""Pełny jawnie zadeklarowany plan, dane wyłącznie syntetyczne."""
import copy
import itertools
import json
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path
import pytest

from localbench.v3.complete_plan_audit import declared_plan_bounds
from localbench.scoring import weight_factor


def row(key,level,score=None,error=False):
    out={'key':key,'level':level}
    if error:out['error']=True
    else:out['score']=score
    return out


def test_complete_case_does_not_determine_full_plan():
    plan=[{'key':str(i),'level':1} for i in range(1000)]
    a=[row(str(i),1,.6) for i in range(800)]
    b=[row(str(i),1,.5 if i<800 else 1.) for i in range(1000)]
    doc={'plan':plan,'a':a,'b':b};before=copy.deepcopy(doc)
    result=declared_plan_bounds(doc)
    assert result['n_plan']==1000 and result['pary']==800 and result['tylko_b']==200
    assert -12.01 <= result['dolna_pp'] <= -12
    assert 8 <= result['gorna_pp'] <= 8.01
    assert result['brak_u_obu']==0 and doc==before
    assert result['status']=='diagnostyka' and result['ranking_decision'] is None


def test_missing_both_can_reverse_sign():
    p=[{'key':k,'level':1} for k in 'abc']
    result=declared_plan_bounds({'plan':p,'a':[row('a',1,.7)],'b':[row('a',1,.3)]})
    assert result['pary']==1 and result['brak_u_obu']==2
    assert result['dolna_pp']<0<result['gorna_pp']
    assert result['zastrzezenie']


def test_all_extreme_completions_contained_in_decimal_bounds():
    p=[{'key':k,'level':lv} for k,lv in [('a',1),('b',2),('c',6)]]
    ar=[row('a',1,.6),row('b',2,.1)]
    br=[row('a',1,.2),row('b',2,None,error=True)]
    result=declared_plan_bounds({'plan':p,'a':ar,'b':br})
    lo=Fraction(str(result['dolna_pp']));hi=Fraction(str(result['gorna_pp']))
    w=[Fraction.from_float(weight_factor(x['level'])) for x in p]
    for b2,a3,b3 in itertools.product([0,1],repeat=3):
        vals=[Fraction.from_float(.6)-Fraction.from_float(.2),
              Fraction.from_float(.1)-b2,Fraction(a3-b3)]
        exact=100*sum(x*y for x,y in zip(w,vals))/sum(w)
        assert lo<=exact<=hi,(result,exact)
    assert result['pary']==1 and result['tylko_a']==1 and result['brak_u_obu']==1
    assert result['bledy_b']==1


@pytest.mark.parametrize('bad', [
    {'plan':[],'a':[],'b':[]},
    {'plan':[{'key':'x','level':True}],'a':[],'b':[]},
    {'plan':[{'key':'x','level':1},{'key':'x','level':1}],'a':[],'b':[]},
    {'plan':[{'key':'x','level':1}],'a':[row('unknown',1,.5)],'b':[]},
    {'plan':[{'key':'x','level':1}],'a':[row('x',2,.5)],'b':[]},
    {'plan':[{'key':'x','level':1}],'a':[row('x',1,.5),row('x',1,.1)],'b':[]},
    {'plan':[{'key':'x','level':1}],'a':[row('x',1,True)],'b':[]},
    {'plan':[{'key':'x','level':1}],'a':[row('x',1,float('nan'))],'b':[]},
    {'plan':[{'key':'x','level':1}],'a':[row('x',1,1.1)],'b':[]},
    {'plan':[{'key':'x','level':1}],'a':[{'key':'x','level':1,'error':'true'}],'b':[]},
    {'plan':[{'key':'x','level':1}],'a':[{'key':'x','level':1,'error':True,'score':.5}],'b':[]},
])
def test_invalid_input_fails_closed_without_fabricated_bound(bad):
    with pytest.raises(ValueError):declared_plan_bounds(bad)


def test_cli_rejects_duplicate_json_and_does_not_echo_secret_marker(tmp_path):
    # Duplicated key is deliberately a fictional sensitive marker: errors cannot echo it.
    path=tmp_path/'synthetic.json'
    path.write_text('{"FAKE_SECRET_928":"a","FAKE_SECRET_928":"b"}',encoding='utf8')
    cli=Path(__file__).resolve().parents[1]/'tools'/'audyt_granice_planu.py'
    run=subprocess.run([sys.executable,str(cli),str(path)],capture_output=True,text=True,check=False)
    assert run.returncode==2 and 'FAKE_SECRET_928' not in run.stdout+run.stderr
    assert json.loads(run.stdout)['status']=='nieznany'


def test_cli_valid_synthetic_example(tmp_path):
    path=tmp_path/'synthetic.json'
    path.write_text(json.dumps({'plan':[{'key':'x','level':1}],'a':[],'b':[]}),encoding='utf8')
    cli=Path(__file__).resolve().parents[1]/'tools'/'audyt_granice_planu.py'
    run=subprocess.run([sys.executable,str(cli),str(path)],capture_output=True,text=True,check=False)
    assert run.returncode==0 and run.stderr==''
    r=json.loads(run.stdout);assert r['brak_u_obu']==1 and r['dolna_pp']==-100 and r['gorna_pp']==100
