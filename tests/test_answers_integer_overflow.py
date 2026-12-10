"""CLI odmawia niekonwertowalnych integerów, zamiast imputować score."""
import json
import subprocess
import sys
import pytest
from localbench import cli
from proc_zegar import zegar


@pytest.mark.parametrize('field',['score','self_grade_pct','self_grade_cumulative_pct'])
@pytest.mark.parametrize('value',[10**350, -(10**350)])
@pytest.mark.parametrize('error',[True, False])
def test_zbyt_wielki_integer_odrzucony_przed_zapisem(field, value, error, tmp_path, capsys):
    rec = {'key':'fake', 'score':0.5, 'answer':'fake', 'error':error, field:value}
    source, md, csv = tmp_path/'source.json', tmp_path/'out.md', tmp_path/'out.csv'
    source.write_text(json.dumps({'models':[{'name':'m','quality':{'tasks':[rec]}}]}))
    before=source.read_bytes(); md.write_text('MD'); csv.write_text('CSV')
    assert cli.main(['answers', str(source), '--out', str(md), '--csv', str(csv)]) == 2
    msg=capsys.readouterr().out
    assert str(source) in msg and field in msg and str(value) not in msg
    assert source.read_bytes()==before and md.read_text()=='MD' and csv.read_text()=='CSV'


@pytest.mark.parametrize('value',[0, 1, -1, 10**100, None, False, '0.5'])
def test_zwykle_wartosci_bez_nowej_odmowy(value, tmp_path):
    source, md, csv = tmp_path/'in.json', tmp_path/'out.md', tmp_path/'out.csv'
    source.write_text(json.dumps({'models':[{'name':'m','quality':{'tasks':[{
        'key':'fake','answer':'a','score':value,'level':1,'domain':'fake'}]}}]}))
    assert cli.main(['answers',str(source),'--out',str(md),'--csv',str(csv)]) == 0
    assert md.exists() and csv.exists()


def test_niepotrzebny_rekord_jest_pomijany(tmp_path):
    source, md, csv = tmp_path/'in.json', tmp_path/'out.md', tmp_path/'out.csv'
    source.write_text(json.dumps({'models':[{'name':'m','quality':{'tasks':[{'score':10**350}]}}]}))
    assert cli.main(['answers',str(source),'--out',str(md),'--csv',str(csv)]) == 0


def test_wielki_integer_jest_odrzucony_rzeczywiste_cli(tmp_path):
    source, md, csv = tmp_path/'in.json', tmp_path/'out.md', tmp_path/'out.csv'
    source.write_text(json.dumps({'models':[{'name':'m','quality':{'tasks':[{'key':'fake','score':10**350}]}}]}))
    p=subprocess.run([sys.executable,'-m','localbench','answers',str(source),'--out',str(md),'--csv',str(csv)],capture_output=True,text=True,timeout=zegar(40))
    assert p.returncode==2 and str(source) in p.stdout and 'score' in p.stdout
    assert 'Traceback' not in p.stderr and not md.exists() and not csv.exists()
