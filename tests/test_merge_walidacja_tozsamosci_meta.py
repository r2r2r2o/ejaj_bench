"""Fikcyjne metadane merge: kontenery nie udają list RunSpec."""
import json
import subprocess
import sys

import pytest
from localbench import cli
from proc_zegar import zegar


@pytest.mark.parametrize('field', ['run_spec_ids', 'run_specs'])
@pytest.mark.parametrize('bad', [False, 0, 1, '', 'abc', {}, {'fake': 1}])
@pytest.mark.parametrize('slot', ['first', 'second'])
def test_odmawia_nielistowej_deklaracji_zanim_powstana_wyjscia(field, bad, slot, tmp_path, monkeypatch, capsys):
    valid, invalid = tmp_path / 'valid.json', tmp_path / 'invalid.json'
    valid.write_text('{"models": [], "meta": {}}', encoding='utf-8')
    invalid.write_text(json.dumps({'models': [], 'meta': {field: bad}}), encoding='utf-8')
    out, md = tmp_path / 'out.json', tmp_path / 'out.md'
    out.write_text('old-json', encoding='utf-8'); md.write_text('old-md', encoding='utf-8')
    before = (valid.read_bytes(), invalid.read_bytes())
    paths = [str(valid), str(invalid)] if slot == 'second' else [str(invalid), str(valid)]
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    assert cli.main(['merge', *paths, '--allow-legacy', '--out', str(md), '--json-out', str(out)]) == 2
    printed = capsys.readouterr().out
    assert str(invalid) in printed and field in printed and 'BŁĄD' in printed
    assert out.read_text(encoding='utf-8') == 'old-json' and md.read_text(encoding='utf-8') == 'old-md'
    assert (valid.read_bytes(), invalid.read_bytes()) == before


@pytest.mark.parametrize('field,value', [('run_spec_ids', None), ('run_spec_ids', []),
                                           ('run_spec_ids', ['synthetic-id']), ('run_specs', None),
                                           ('run_specs', []), ('run_specs', [{'run_spec_id': 'synthetic-id'}])])
def test_null_i_listy_tozsamosci_nadal_dozwolone(field, value, tmp_path, monkeypatch):
    source, out, md = tmp_path / 'in.json', tmp_path / 'out.json', tmp_path / 'out.md'
    source.write_text(json.dumps({'meta': {field: value}, 'models': []}), encoding='utf-8')
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    assert cli.main(['merge', str(source), '--allow-legacy', '--out', str(md), '--json-out', str(out)]) == 0
    assert json.loads(out.read_text(encoding='utf-8'))['models'] == []


def test_prawdziwy_cli_podaje_plik_i_pole(tmp_path):
    source = tmp_path / 'bad.json'; source.write_text('{"models": [], "meta": {"run_spec_ids": 3}}')
    md = tmp_path / 'report.md'
    p = subprocess.run([sys.executable, '-m', 'localbench', 'merge', str(source), '--out', str(md)],
                       capture_output=True, text=True, timeout=zegar(40))
    assert p.returncode == 2 and str(source) in p.stdout and 'run_spec_ids' in p.stdout
    assert 'Traceback' not in p.stderr and not md.exists()


@pytest.mark.parametrize('field,bad', [
    ('run_spec_ids', None), ('run_spec_ids', False), ('run_spec_ids', 7),
    ('run_spec_ids', {}), ('run_spec_ids', ['not-id']),
    ('run_specs', None), ('run_specs', False), ('run_specs', 'bad'),
    ('run_specs', 7), ('run_specs', []),
])
def test_odmawia_zlych_elementow_w_deklaracjach(field, bad, tmp_path, monkeypatch, capsys):
    valid = 'good-id' if field == 'run_spec_ids' else {'run_spec_id': 'good-id'}
    source, out, md = tmp_path / 'bad.json', tmp_path / 'out.json', tmp_path / 'out.md'
    source.write_text(json.dumps({'models': [], 'meta': {field: [valid, bad]}}), encoding='utf-8')
    out.write_text('old-json', encoding='utf-8'); md.write_text('old-md', encoding='utf-8')
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    assert cli.main(['merge', str(source), '--allow-legacy', '--out', str(md), '--json-out', str(out)]) == 2
    message = capsys.readouterr().out
    assert str(source) in message and field in message and 'BŁĄD' in message
    assert out.read_text(encoding='utf-8') == 'old-json' and md.read_text(encoding='utf-8') == 'old-md'
