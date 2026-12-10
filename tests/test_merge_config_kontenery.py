"""Walidacja config przed ekstrakcją tożsamości w merge."""
import json
import subprocess
import sys
import pytest
from localbench import cli
from proc_zegar import zegar


@pytest.mark.parametrize('bad', [False, 0, 4, '', 'sensitive-value', [], [1]])
@pytest.mark.parametrize('identified', [False, True])
@pytest.mark.parametrize('later', [False, True])
def test_config_odrzucony_przed_zapisem(tmp_path, monkeypatch, capsys, bad, identified, later):
    quality = {'run_spec_id': 'fake-id', 'tasks': []} if identified else None
    doc = {'models': [{'name': 'fake', 'config': bad, 'quality': quality}]}
    good, invalid = tmp_path/'good.json', tmp_path/'invalid.json'
    good.write_text('{"models": []}', encoding='utf-8')
    invalid.write_text(json.dumps(doc), encoding='utf-8')
    before = (good.read_bytes(), invalid.read_bytes())
    out, md = tmp_path/'output.json', tmp_path/'output.md'
    out.write_text('json sentinel'); md.write_text('markdown sentinel')
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    paths = [str(good), str(invalid)] if later else [str(invalid), str(good)]
    rc = cli.main(['merge', *paths, '--allow-legacy', '--out', str(md), '--json-out', str(out)])
    text = capsys.readouterr().out
    assert rc == 2 and str(invalid) in text and 'config' in text
    assert 'sensitive-value' not in text
    assert (good.read_bytes(), invalid.read_bytes()) == before
    assert out.read_text() == 'json sentinel' and md.read_text() == 'markdown sentinel'


@pytest.mark.parametrize('config', [None, {}, {'base_url': 'http://example.invalid'}])
def test_prawidlowe_lub_brak_config(config, tmp_path, monkeypatch):
    source, out, md = tmp_path/'in.json', tmp_path/'out.json', tmp_path/'out.md'
    source.write_text(json.dumps({'models':[{'name':'fake','config':config}]}), encoding='utf-8')
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    assert cli.main(['merge', str(source), '--out', str(md), '--json-out', str(out)]) == 0
    assert json.loads(out.read_text())['models'][0]['config'] == config


def test_config_rzeczywisty_cli(tmp_path):
    source = tmp_path/'input.json'; source.write_text('{"models":[{"name":"a","config":"bad"}]}')
    md = tmp_path/'out.md'
    p = subprocess.run([sys.executable, '-m', 'localbench', 'merge', str(source), '--out', str(md)], capture_output=True, text=True, timeout=zegar(30))
    assert p.returncode == 2 and str(source) in p.stdout and 'config' in p.stdout
    assert 'Traceback' not in p.stderr and not md.exists()
