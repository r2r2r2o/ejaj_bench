"""Ochrona artefaktów resume: wyłącznie syntetyczne pliki lokalne."""
import json
import os
import subprocess
import sys
from argparse import Namespace
from pathlib import Path

import pytest
from localbench import cli, sandbox_stamp
from proc_zegar import zegar


def _payload(score=.5):
    return {'models': [{'name': 'fake', 'quality': {'run_spec_id': 'fake-id',
        'planned_keys': ['fake-key'], 'tasks': [
        {'key': 'fake-key', 'domain': 'x', 'level': 1, 'score': score}]}}]}


def _files(tmp_path):
    base, patch = tmp_path / 'base.json', tmp_path / 'patch.json'
    base.write_text(json.dumps(_payload()), encoding='utf-8')
    patch.write_text(json.dumps(_payload(1)), encoding='utf-8')
    return base, patch


def _args(base, patch, out, report):
    return Namespace(base=str(base), patch=[str(patch)], out=str(out),
                     report=None if report is None else str(report), allow_legacy=True)


@pytest.mark.parametrize('target, alias', [
    ('base', 'same'), ('patch', 'same'), ('out', 'same'),
    ('base', 'symlink'), ('patch', 'hardlink'), ('out', 'symlink'), ('out', 'hardlink')])
def test_odmawia_kolizji_raportu_przed_jakimkolwiek_zapisem(tmp_path, target, alias, monkeypatch, capsys):
    base, patch = _files(tmp_path)
    out = tmp_path / 'out.json'
    if alias == 'hardlink' and target == 'out':
        out.write_text('old output', encoding='utf-8')
    dest = {'base': base, 'patch': patch, 'out': out}[target]
    report = tmp_path / 'report.md'
    if alias == 'same':
        report = dest
    elif alias == 'symlink':
        try:
            report.symlink_to(dest.name)
        except (OSError, NotImplementedError) as exc:
            pytest.skip(f'symlink niedostępny: {exc}')
    else:
        try:
            os.link(dest, report)
        except (OSError, NotImplementedError) as exc:
            pytest.skip(f'hardlink niedostępny: {exc}')
    before = (base.read_bytes(), patch.read_bytes(), out.read_bytes() if out.exists() else None)
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    assert cli.cmd_resume(_args(base, patch, out, report)) == 2
    assert 'koliz' in capsys.readouterr().out.lower()
    assert (base.read_bytes(), patch.read_bytes(), out.read_bytes() if out.exists() else None) == before


@pytest.mark.parametrize('report', [True, False])
def test_dopuszcza_json_w_miejscu_bazy_przy_oddzielnym_raporcie(tmp_path, report, monkeypatch):
    base, patch = _files(tmp_path)
    md = tmp_path / 'result.md' if report else None
    before_patch = patch.read_bytes()
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    assert cli.cmd_resume(_args(base, patch, base, md)) == 0
    assert json.loads(base.read_text(encoding='utf-8'))['models'][0]['name'] == 'fake'
    assert patch.read_bytes() == before_patch
    if report:
        assert md.read_text(encoding='utf-8').startswith('# ')


def test_rzeczywisty_cli_odmawia_aliasu_latki(tmp_path):
    base, patch = _files(tmp_path)
    before = (base.read_bytes(), patch.read_bytes())
    out = tmp_path / 'out.json'
    p = subprocess.run([sys.executable, '-m', 'localbench', 'resume', str(base), str(patch),
                        '--out', str(out), '--report', str(patch)], capture_output=True,
                       text=True, timeout=zegar(40))
    assert p.returncode == 2 and 'koliz' in p.stdout.lower() and 'Traceback' not in p.stderr
    assert (base.read_bytes(), patch.read_bytes()) == before and not out.exists()


def test_awaria_sprawdzania_nie_powoduje_zapisu(tmp_path, monkeypatch, capsys):
    base, patch = _files(tmp_path)
    out, report = tmp_path / 'out.json', tmp_path / 'result.md'
    before = (base.read_bytes(), patch.read_bytes())
    real_stat = Path.stat
    def failing_stat(self, *args, **kwargs):
        if self == report:
            raise PermissionError('synthetic')
        return real_stat(self, *args, **kwargs)
    monkeypatch.setattr(Path, 'stat', failing_stat)
    assert cli.cmd_resume(_args(base, patch, out, report)) == 2
    assert 'nie można sprawdzić' in capsys.readouterr().out.lower()
    assert (base.read_bytes(), patch.read_bytes()) == before and not out.exists()
