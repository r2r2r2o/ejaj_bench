"""Błąd tworzenia raportu resume nie powinien uprzednio nadpisać JSON."""
import json
import subprocess
import sys
from copy import deepcopy

from localbench import cli, sandbox_stamp
from localbench.report import render_markdown, write_markdown
from proc_zegar import zegar


def _payload():
    return {'models': [{'name': 'fake', 'errors': [42], 'quality': {
        'run_spec_id': 'fake-id', 'planned_keys': ['x'],
        'tasks': [{'key': 'x', 'domain': 'fake', 'level': 1, 'score': 1.0}]}}]}


def test_blad_renderowania_odmowa_przed_zapisem(tmp_path, monkeypatch, capsys):
    base, patch, out, md = (tmp_path / n for n in ('base.json', 'patch.json', 'out.json', 'report.md'))
    base.write_text(json.dumps(_payload())); patch.write_text(json.dumps(deepcopy(_payload())))
    out.write_text('JSON_SENTINEL'); md.write_text('MD_SENTINEL')
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    rc = cli.main(['resume', str(base), str(patch), '--out', str(out), '--report', str(md)])
    assert rc == 2
    assert 'raport' in capsys.readouterr().out.lower()
    assert out.read_text() == 'JSON_SENTINEL' and md.read_text() == 'MD_SENTINEL'


def test_rzeczywisty_cli_nie_nadpisuje_plikow_przy_bledzie_raportu(tmp_path):
    base, patch, out, md = (tmp_path / n for n in ('base.json', 'patch.json', 'out.json', 'report.md'))
    base.write_text(json.dumps(_payload())); patch.write_text(json.dumps(_payload()))
    out.write_text('JSON_SENTINEL'); md.write_text('MD_SENTINEL')
    proc = subprocess.run([sys.executable, '-m', 'localbench', 'resume', str(base), str(patch),
                           '--out', str(out), '--report', str(md)], capture_output=True, text=True, timeout=zegar(30))
    assert proc.returncode == 2 and 'raport' in proc.stdout.lower()
    assert 'Traceback' not in proc.stderr
    assert out.read_text() == 'JSON_SENTINEL' and md.read_text() == 'MD_SENTINEL'


def test_publiczny_writer_zapisuje_dokladnie_wyrenderowany_tekst(tmp_path):
    results = {'models': []}
    dest = tmp_path / 'zagniezdzone' / 'wynik.md'
    text = render_markdown(results)
    assert write_markdown(results, str(dest)) == str(dest)
    assert dest.read_text(encoding='utf-8') == text


def test_bez_raportu_nie_wymusza_renderowania(tmp_path, monkeypatch):
    base, patch, out = (tmp_path / n for n in ('base.json', 'patch.json', 'out.json'))
    base.write_text(json.dumps(_payload())); patch.write_text(json.dumps(_payload()))
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    assert cli.main(['resume', str(base), str(patch), '--out', str(out)]) == 0
    assert json.loads(out.read_text())['models'][0]['quality']['pct'] == 100.0
