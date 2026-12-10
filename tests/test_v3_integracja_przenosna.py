"""Bramka kontraktu v3 jest dostępna w repo bez notatek operatora."""
import json
from pathlib import Path
import subprocess
import sys
from proc_zegar import zegar


ROOT = Path(__file__).resolve().parents[1]


def test_audyt_katalogu_bez_artefaktow_sesji(monkeypatch, tmp_path):
    monkeypatch.delenv('LOCALBENCH_NOTES', raising=False)
    target = tmp_path / 'audit.json'
    run = subprocess.run(
        [sys.executable, '-B', str(ROOT / 'tools/v3_audyt.py'), '--output', str(target)],
        cwd=tmp_path, capture_output=True, text=True, encoding='utf-8', timeout=zegar(60),
    )
    assert run.returncode == 0, run.stderr or run.stdout
    report = json.loads(target.read_text(encoding='utf-8'))
    assert report['ok'] is True
    checks = {entry['nazwa']: entry for entry in report['checks']}
    assert checks['manifest_i_spec_per_task']['policzone'] == 1786
    assert checks['komentarze_TASK_SPEC_V3']['policzone'] == 1786
    assert 'trudnosc_float_B_do_U' not in checks


def test_generator_sprawdza_aktualny_manifest_bez_zapisu(monkeypatch, tmp_path):
    monkeypatch.delenv('LOCALBENCH_NOTES', raising=False)
    manifest = ROOT / 'manifest/task-spec-v3.json'
    before = manifest.read_bytes()
    run = subprocess.run(
        [sys.executable, '-B', str(ROOT / 'tools/v3_migracja.py'), '--check'],
        cwd=tmp_path, capture_output=True, text=True, encoding='utf-8', timeout=zegar(60),
    )
    assert run.returncode == 0, run.stderr or run.stdout
    assert json.loads(run.stdout)['zgodny'] is True
    assert manifest.read_bytes() == before


def test_generator_odmawia_manifestu_z_powtorzonym_kluczem(monkeypatch, tmp_path, capsys):
    from tools import v3_migracja

    target = tmp_path / 'manifest.json'
    raw = b'{"task_count": 9999, "task_count": 1}'
    target.write_bytes(raw)
    monkeypatch.setattr(v3_migracja, 'MANIFEST', target)
    monkeypatch.setattr(v3_migracja, 'manifest_data', lambda: {'task_count': 1})
    assert v3_migracja.check_manifest() == 1
    assert json.loads(capsys.readouterr().out)['zgodny'] is False
    assert target.read_bytes() == raw


def test_samoocena_ma_zerowa_wage_w_obu_trybach(monkeypatch):
    from localbench.v3.config import v3_status

    for mode in ('0', '1'):
        monkeypatch.setenv('LOCALBENCH_V3', mode)
        assert v3_status()['self_grade_weight_in_ranking'] == 0.0
