"""Opcjonalne, offline zliczanie pozycji ról samooceny bez score."""
import json
import subprocess
import sys
from pathlib import Path
import pytest

from tools.audits.order_audit import audit_order
from proc_zegar import zegar

ROOT=Path(__file__).resolve().parents[1]


def test_counts_valid_missing_and_invalid_orders_without_content():
    rows=[{'self_grade_answer_order':['wlasna','wzorzec','kontrola'],'score':.9,'key':'SEKRET_TASK'},
          {'self_grade_answer_order':['kontrola','wlasna','wzorzec']},
          {'self_grade_answer_order':[]}, {'self_grade_answer_order':None}, {},
          {'self_grade_answer_order':['wlasna','wlasna','kontrola']},
          {'self_grade_answer_order':['wlasna','wzorzec',3]},'invalid_row']
    r=audit_order(rows)
    assert r['status']=='niepelny'
    assert (r['wszystkie'],r['poprawne'],r['brak'],r['niepoprawne'])==(8,2,3,3)
    assert r['pozycje']=={'wlasna':[1,1,0],'wzorzec':[0,1,1],'kontrola':[1,0,1]}
    assert sum(r['permutacje'].values())==2 and len(r['permutacje'])==6
    assert 'SEKRET_TASK' not in json.dumps(r) and 'score' not in json.dumps(r)


def test_clean_six_balanced_orders_do_not_claim_bias_or_calibration():
    import itertools
    rows=[{'self_grade_answer_order':list(p)} for p in itertools.permutations(['wlasna','wzorzec','kontrola'])]
    r=audit_order(rows)
    assert r['status']=='ograniczony' and r['poprawne']==6
    assert all(x==[2,2,2] for x in r['pozycje'].values())
    assert 'nie' in r['zastrzezenie'].lower()
    assert 'bias' not in r and 'ranking' not in r


@pytest.mark.parametrize('bad',[None,{},'x',1])
def test_bad_row_container_rejected(bad):
    with pytest.raises(ValueError):audit_order(bad)


def test_empty_rows_are_incomplete_not_proof_of_balance():
    r=audit_order([]);assert r['status']=='niepelny' and r['poprawne']==0


def test_cli_explicit_bench_file_and_no_leaking_input(tmp_path):
    doc={'models':[{'name':'model-secret','quality':{'tasks':[{'key':'task-secret','self_grade_answer_order':['wlasna','wzorzec','kontrola']}]}}]}
    f=tmp_path/'sensitive-path.json';f.write_text(json.dumps(doc))
    p=subprocess.run([sys.executable,str(ROOT/'tools/audyt_kolejnosci_selfgrade.py'),str(f)],text=True,capture_output=True,timeout=zegar(20))
    assert p.returncode==0
    r=json.loads(p.stdout);assert r['status']=='ograniczony' and r['modele'][0]['poprawne']==1
    assert 'secret' not in p.stdout and 'sensitive' not in p.stdout


@pytest.mark.parametrize('bad',['{"models":[],"models":[]}', '{"models":[{"quality":{"tasks":[NaN]}}]}','[', '"x"'])
def test_cli_rejects_malformed_or_duplicate_json_without_echo(tmp_path,bad):
    f=tmp_path/'secret-path.json';f.write_text(bad)
    p=subprocess.run([sys.executable,str(ROOT/'tools/audyt_kolejnosci_selfgrade.py'),str(f)],text=True,capture_output=True,timeout=zegar(20))
    assert p.returncode==2 and json.loads(p.stdout)['status']=='nieznany'
    assert 'secret' not in p.stdout and 'Traceback' not in p.stderr
