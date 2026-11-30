"""Fikcyjny dowód zgodności krótkiego opisu CLI z trzema jego statusami."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT=Path(__file__).resolve().parents[1]
CLI=ROOT/'tools/audyt_kolejnosci_selfgrade.py'


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3','1')


def test_readme_wyjasnia_ograniczenia_i_statusy():
    text=(ROOT/'README.md').read_text(encoding='utf8')
    section=text.split('`python tools/audyt_kolejnosci_selfgrade.py wyniki.json`',1)[1].split('\n\n',1)[0]
    assert 'self_grade_answer_order' in section
    assert all(s in section for s in ('ograniczony','niepelny','nieznany'))
    assert 'nie dowodzi' in section


@pytest.mark.parametrize('rows,code,status', [
    ([{'self_grade_answer_order':['wlasna','wzorzec','kontrola']}],0,'ograniczony'),
    ([{'self_grade_answer_order':[]}],1,'niepelny'),
    (None,2,'nieznany')])
def test_cli_trzy_statusy(rows,code,status,tmp_path):
    doc={'models':[{'name':'FAKE_PRIVATE_MODEL','quality':{'tasks':rows}}]}
    p=tmp_path/'FAKE_PRIVATE_PATH';p.write_text(json.dumps(doc),encoding='utf8')
    out=subprocess.run([sys.executable,str(CLI),str(p)],capture_output=True,text=True,timeout=20)
    assert out.returncode==code and json.loads(out.stdout)['status']==status
    assert 'FAKE_PRIVATE' not in out.stdout+out.stderr
