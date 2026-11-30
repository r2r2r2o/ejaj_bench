"""Scenariusze zapisu wyłącznie na fikcyjnych plikach w tmp_path."""
from argparse import Namespace
import json
from pathlib import Path
import pytest
from localbench import cli, report, sandbox_stamp


def base():
    return {'models':[{'name':'synthetic','quality':{'run_spec_id':'fake-id','planned_keys':['k'],'tasks':[{'key':'k','domain':'x','level':1,'score':.5}]}}]}


def test_wyjscie_to_baza_przerwany_dump_moze_ja_zepsuc(tmp_path,monkeypatch):
    src=tmp_path/'base.json';src.write_text(json.dumps(base()))
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *_:None)
    monkeypatch.setattr(sandbox_stamp,'ensure_sandbox_status',lambda *_:None)
    def fail_dump(_obj,fh,**kwargs):
        fh.write('{"partial":');raise OSError('synthetic I/O fault')
    monkeypatch.setattr(report.json,'dump',fail_dump)
    with pytest.raises(OSError):
        cli.cmd_resume(Namespace(base=str(src),patch=[],out=str(src),report=None,allow_legacy=True))
    assert src.read_text()=='{"partial":'


def test_json_powstaje_zanim_nieudany_raport(tmp_path,monkeypatch):
    src=tmp_path/'base.json';src.write_text(json.dumps(base()))
    out=tmp_path/'out.json';report_path=tmp_path/'existing_dir';report_path.mkdir()
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *_:None)
    monkeypatch.setattr(sandbox_stamp,'ensure_sandbox_status',lambda *_:None)
    with pytest.raises(OSError):
        cli.cmd_resume(Namespace(base=str(src),patch=[],out=str(out),report=str(report_path),allow_legacy=True))
    assert json.loads(out.read_text())['models'][0]['quality']['tasks'][0]['key']=='k'
    assert json.loads(src.read_text())==base()


def test_readme_odroznia_zapis_json_i_checkpoint():
    text=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf8').lower()
    assert 'json i markdown nie tworzą jednej transakcji' in text
    assert 'plik wynikowy json nie jest zapisywany atomowo' in text
