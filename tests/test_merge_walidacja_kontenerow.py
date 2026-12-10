"""Wadliwe kontenery odrzucane przed tożsamością i zapisem."""
import json
import subprocess
import sys

import pytest
from localbench import cli
from proc_zegar import zegar


@pytest.mark.parametrize('field,wrong', [
    ('models', None), ('models', False), ('models', 0), ('models', ''), ('models', {}),
    ('models', 1), ('models', 'bad'),
    ('meta', None), ('meta', False), ('meta', 0), ('meta', ''), ('meta', []),
    ('meta', 1), ('meta', 'bad'),
])
@pytest.mark.parametrize('later', [False, True])
def test_ostrzega_wlasciwy_plik_i_nie_zapisuje(field, wrong, later, tmp_path, monkeypatch, capsys):
    good = tmp_path / 'good.json'; bad = tmp_path / 'bad.json'
    good.write_text('{"meta": {}, "models": []}', encoding='utf-8')
    document = {'meta': {}, 'models': []}; document[field] = wrong
    bad.write_text(json.dumps(document), encoding='utf-8')
    before = (good.read_bytes(), bad.read_bytes())
    out, md = tmp_path / 'out.json', tmp_path / 'out.md'
    out.write_text('JSON_SENTINEL', encoding='utf-8'); md.write_text('MD_SENTINEL', encoding='utf-8')
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    paths = [str(good), str(bad)] if later else [str(bad), str(good)]
    assert cli.main(['merge', *paths, '--allow-legacy', '--out', str(md), '--json-out', str(out)]) == 2
    printed = capsys.readouterr().out
    assert str(bad) in printed and field in printed and 'BŁĄD' in printed
    assert (good.read_bytes(), bad.read_bytes()) == before
    assert out.read_text(encoding='utf-8') == 'JSON_SENTINEL'
    assert md.read_text(encoding='utf-8') == 'MD_SENTINEL'


@pytest.mark.parametrize('document', [{}, {'models': []}, {'meta': {}}, {'meta': {}, 'models': []}])
def test_brak_kontenera_i_prawidlowe_puste_sa_nadal_dozwolone(document, tmp_path, monkeypatch):
    source = tmp_path / 'good.json'; source.write_text(json.dumps(document), encoding='utf-8')
    out, md = tmp_path / 'out.json', tmp_path / 'out.md'
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    assert cli.main(['merge', str(source), '--allow-legacy', '--out', str(md), '--json-out', str(out)]) == 0
    assert json.loads(out.read_text(encoding='utf-8'))['models'] == [] and md.is_file()


def test_rzeczywisty_cli_odmawia_nieprawidlowych_models(tmp_path):
    source = tmp_path / 'bad.json'; source.write_text('{"models": false}', encoding='utf-8')
    out = tmp_path / 'report.md'
    proc = subprocess.run([sys.executable, '-m', 'localbench', 'merge', str(source), '--out', str(out)],
                          capture_output=True, text=True, timeout=zegar(40))
    assert proc.returncode == 2 and str(source) in proc.stdout and 'models' in proc.stdout
    assert 'Traceback' not in proc.stderr and not out.exists()
    assert source.read_text(encoding='utf-8') == '{"models": false}'
