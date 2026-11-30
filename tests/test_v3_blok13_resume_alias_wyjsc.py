"""Wyłącznie fikcyjne pliki tymczasowe, próba kolejności zapisów."""
from argparse import Namespace
import json,os
from pathlib import Path
import pytest
from localbench import cli,sandbox_stamp


def payload():
    return {'models':[{'name':'fake','quality':{'tasks':[{'key':'k','domain':'x','level':1,'score':.5}]}}]}


@pytest.mark.parametrize('alias',['same','symlink','hardlink'])
def test_raport_nie_nadpisuje_wykrytego_aliasu_json(alias,tmp_path,monkeypatch):
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *_:None)
    monkeypatch.setattr(sandbox_stamp,'ensure_sandbox_status',lambda *_:None)
    base=tmp_path/'base.json';out=tmp_path/'out.json';other=tmp_path/'report.md'
    base.write_text(json.dumps(payload()),encoding='utf8')
    if alias=='same': other=out
    elif alias=='symlink':
        try:other.symlink_to(out.name)
        except (OSError,NotImplementedError) as exc:pytest.skip(f'symlink unavailable: {type(exc).__name__}')
    else:
        out.write_text('old',encoding='utf8')
        try:os.link(out,other)
        except (OSError,NotImplementedError) as exc:pytest.skip(f'hardlink unavailable: {type(exc).__name__}')
    before=out.read_bytes() if out.exists() else None
    args=Namespace(base=str(base),patch=[],out=str(out),report=str(other),allow_legacy=True)
    assert cli.cmd_resume(args)==2
    assert (out.read_bytes() if out.exists() else None)==before
    assert json.loads(base.read_text(encoding='utf8'))==payload()


def test_raport_nie_nadpisuje_wykrytego_aliasu_bazy(tmp_path,monkeypatch):
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *_:None)
    monkeypatch.setattr(sandbox_stamp,'ensure_sandbox_status',lambda *_:None)
    base=tmp_path/'base.json';out=tmp_path/'out.json';base.write_text(json.dumps(payload()),encoding='utf8')
    args=Namespace(base=str(base),patch=[],out=str(out),report=str(base),allow_legacy=True)
    assert cli.cmd_resume(args)==2
    assert json.loads(base.read_text(encoding='utf8'))==payload()
    assert not out.exists()


def test_readme_ostrzega_o_aliasie_raportu():
    text=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf8').lower()
    assert 'resume` odmawia przed zapisem znanych kolizji `--report`' in text
    assert 'nie chroni przed wyścigami' in text
