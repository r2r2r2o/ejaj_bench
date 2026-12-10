"""Falsy kontenery i meta: fikcyjna baza, łatka oraz checkpoint."""
import json
import subprocess
import sys
from copy import deepcopy

import pytest
from localbench import cli, sandbox_stamp
from proc_zegar import zegar


BASE = {'models': [{'name': 'fake', 'quality': {'run_spec_id': 'fake-id',
    'planned_keys': ['a', 'b'], 'tasks': [
    {'key': 'a', 'level': 1, 'domain': 'x', 'score': .5}]}}]}
PATCH = {'models': [{'name': 'fake', 'quality': {'run_spec_id': 'fake-id',
    'planned_keys': ['a', 'b'], 'tasks': [
    {'key': 'b', 'level': 1, 'domain': 'x', 'score': 1}]}}]}


@pytest.mark.parametrize('slot', ['base', 'patch'])
@pytest.mark.parametrize('wrong', [None, False, 0, '', [], 'bad'])
def test_meta_ma_byc_obiektem_przy_obecnosci(slot, wrong, tmp_path, monkeypatch, capsys):
    base, patch = deepcopy(BASE), deepcopy(PATCH)
    (base if slot == 'base' else patch)['meta'] = wrong
    _odmowa(tmp_path, monkeypatch, capsys, base, patch, slot, 'meta')


@pytest.mark.parametrize('slot', ['base', 'patch'])
@pytest.mark.parametrize('wrong', [False, 0, '', [], 'bad'])
def test_quality_ma_byc_obiektem_lub_null(slot, wrong, tmp_path, monkeypatch, capsys):
    base, patch = deepcopy(BASE), deepcopy(PATCH)
    (base if slot == 'base' else patch)['models'][0]['quality'] = wrong
    _odmowa(tmp_path, monkeypatch, capsys, base, patch, slot, 'quality')


@pytest.mark.parametrize('slot', ['base', 'patch'])
@pytest.mark.parametrize('wrong', [False, 0, '', {}, 'bad'])
def test_tasks_ma_byc_lista_lub_null(slot, wrong, tmp_path, monkeypatch, capsys):
    base, patch = deepcopy(BASE), deepcopy(PATCH)
    (base if slot == 'base' else patch)['models'][0]['quality']['tasks'] = wrong
    _odmowa(tmp_path, monkeypatch, capsys, base, patch, slot, 'tasks')


def _odmowa(tmp_path, monkeypatch, capsys, base, patch, slot, field):
    b, p, out = tmp_path / 'base.json', tmp_path / 'patch.json', tmp_path / 'out.json'
    b.write_text(json.dumps(base), encoding='utf-8'); p.write_text(json.dumps(patch), encoding='utf-8')
    out.write_text('sentinel', encoding='utf-8')
    before = (b.read_bytes(), p.read_bytes())
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    assert cli.main(['resume', str(b), str(p), '--out', str(out), '--allow-legacy']) == 2
    message = capsys.readouterr().out
    assert str(b if slot == 'base' else p) in message and field in message and 'BŁĄD' in message
    assert out.read_text(encoding='utf-8') == 'sentinel'
    assert (b.read_bytes(), p.read_bytes()) == before


@pytest.mark.parametrize('slot,field', [('base', 'quality'), ('base', 'tasks'),
                                         ('patch', 'quality'), ('patch', 'tasks')])
def test_null_quality_lub_tasks_teraz_odrzucone(slot, field, tmp_path, monkeypatch):
    bdoc, pdoc = deepcopy(BASE), deepcopy(PATCH)
    doc = bdoc if slot == 'base' else pdoc
    if field == 'quality': doc['models'][0]['quality'] = None
    else: doc['models'][0]['quality']['tasks'] = None
    b, p, out = tmp_path / 'base.json', tmp_path / 'patch.json', tmp_path / 'out.json'
    b.write_text(json.dumps(bdoc), encoding='utf-8'); p.write_text(json.dumps(pdoc), encoding='utf-8')
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    assert cli.main(['resume', str(b), str(p), '--out', str(out), '--allow-legacy']) == 2
    assert not out.exists()


def test_checkpoint_top_level_dalej_sie_laduje(tmp_path, monkeypatch):
    base = tmp_path / 'base.json'; patch = tmp_path / 'patch.json'; out = tmp_path / 'out.json'
    base.write_text(json.dumps(BASE), encoding='utf-8')
    patch.write_text(json.dumps({'model': 'fake', **PATCH['models'][0]['quality'], 'total': 2}), encoding='utf-8')
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    assert cli.main(['resume', str(base), str(patch), '--out', str(out), '--allow-legacy']) == 0
    assert [t['key'] for t in json.loads(out.read_text())['models'][0]['quality']['tasks']] == ['a', 'b']


def test_rzeczywisty_cli_nie_ignoruje_false_w_tasks(tmp_path):
    base, patch, out = tmp_path / 'base.json', tmp_path / 'patch.json', tmp_path / 'out.json'
    base.write_text(json.dumps(BASE), encoding='utf-8')
    p = deepcopy(PATCH); p['models'][0]['quality']['tasks'] = False
    patch.write_text(json.dumps(p), encoding='utf-8')
    proc = subprocess.run([sys.executable, '-m', 'localbench', 'resume', str(base), str(patch),
                           '--out', str(out)], capture_output=True, text=True, timeout=zegar(40))
    assert proc.returncode == 2 and str(patch) in proc.stdout and 'tasks' in proc.stdout
    assert 'Traceback' not in proc.stderr and not out.exists()
