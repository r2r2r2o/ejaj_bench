"""Opcjonalny audyt trudności nie wymaga artefaktów zakończonej migracji."""
import json
from pathlib import Path
import subprocess
import sys

import pytest
from tools import v3_audyt
from proc_zegar import zegar


ROOT = Path(__file__).resolve().parents[1]


def test_audyt_przyjmuje_sam_jawny_plik_trudnosci(tmp_path, monkeypatch, v3_notes_documents):
    dane = json.loads((v3_notes_documents / 'ocena_trudnosci.json').read_text(encoding='utf-8'))
    manifest = json.loads((ROOT / 'manifest/tasks-manifest.json').read_text(encoding='utf-8'))
    dane['meta']['tasks_set_label'] = manifest['set_label']
    source = tmp_path / 'dane.json'
    source.write_text(json.dumps(dane), encoding='utf-8')
    output = tmp_path / 'raport.json'
    # Jawny plik ma pierwszeństwo przed odziedziczonym środowiskiem.
    monkeypatch.setenv('LOCALBENCH_NOTES', str(tmp_path / 'nieistniejacy-katalog'))
    run = subprocess.run(
        [sys.executable, '-B', str(ROOT / 'tools/v3_audyt.py'), '--difficulty', str(source),
         '--output', str(output)],
        cwd=tmp_path, capture_output=True, text=True, encoding='utf-8', timeout=zegar(60),
    )
    assert run.returncode == 0, run.stderr or run.stdout
    report = json.loads(output.read_text(encoding='utf-8'))
    checks = {entry['nazwa']: entry for entry in report['checks']}
    assert checks['komentarze_TASK_SPEC_V3']['policzone'] == manifest['task_count']
    assert checks['trudnosc_float_B_do_U']['policzone'] == manifest['task_count']
    assert report['ok'] is True


def test_stare_notatki_bez_kolejki_nadal_dzialaja(tmp_path, v3_notes_documents):
    source = tmp_path / 'ocena_trudnosci.json'
    source.write_bytes((v3_notes_documents / source.name).read_bytes())
    assert v3_audyt.main(notes=tmp_path) == 0


@pytest.mark.parametrize('label', [None, 'ts-000000000000'])
def test_jawny_plik_trudnosci_wymaga_wersji_zestawu(label, tmp_path, v3_notes_documents):
    dane = json.loads((v3_notes_documents / 'ocena_trudnosci.json').read_text(encoding='utf-8'))
    if label is not None:
        dane['meta']['tasks_set_label'] = label
    source = tmp_path / 'dane.json'
    source.write_text(json.dumps(dane), encoding='utf-8')
    output = tmp_path / 'raport.json'
    assert v3_audyt.main(output=output, difficulty=source) == 1
    report = json.loads(output.read_text(encoding='utf-8'))
    check = next(c for c in report['checks'] if c['nazwa'] == 'trudnosc_float_B_do_U')
    assert check['ok'] is False
    assert any('tasks_set_label' in error for error in check['bledy'])


def test_wyjscie_nie_moze_nadpisac_jawnego_pliku_trudnosci(tmp_path):
    source = tmp_path / 'dane.json'
    source.write_bytes(b'{}')
    assert v3_audyt.main(output=source, difficulty=source) == 2
    assert source.read_bytes() == b'{}'


def test_domyslny_audyt_chroni_kanoniczne_dane(tmp_path, monkeypatch):
    source = tmp_path / 'dane.json'
    source.write_bytes(b'{}')
    monkeypatch.setattr(v3_audyt, 'DIFFICULTY_DATA', source)
    monkeypatch.setattr(v3_audyt, 'NOTES', None)
    assert v3_audyt.main(output=source) == 2
    assert source.read_bytes() == b'{}'


def test_domyslny_audyt_dziala_bez_kanonicznych_danych(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(v3_audyt, 'DIFFICULTY_DATA', tmp_path / 'nieistniejacy.json')
    monkeypatch.setattr(v3_audyt, 'NOTES', None)
    assert v3_audyt.main() == 0
    result = json.loads(capsys.readouterr().out.splitlines()[0])
    assert result['wszystkie_ok'] is True and result['checks'] == 5
