"""Nieobecne jawne ustawienia: ostrzeżenie, bez uruchomienia backendu."""
import os
import subprocess
import sys

import pytest
from localbench import autobench, cli, runner
from localbench.config import ModelConfig
from proc_zegar import zegar


@pytest.mark.parametrize('command', ['run', 'autobench'])
@pytest.mark.parametrize('state', ['missing', 'present', 'omitted'])
def test_ostrzezenie_nie_zmienia_rc_i_ustawien(command, state, tmp_path, monkeypatch, capsys):
    path = tmp_path / 'brak z przestrzenią.yaml'
    if state == 'present': path.write_text('seed: 13\n', encoding='utf-8')
    options = [] if state == 'omitted' else ['--settings-file', str(path)]
    monkeypatch.delenv('BENCH_SEED', raising=False)
    seen = {}
    if command == 'run':
        monkeypatch.setattr(cli, 'load_models', lambda _: [ModelConfig(name='fake')])
        monkeypatch.setattr(runner, 'run_all', lambda models, settings, layers, outdir, **kw:
                            seen.update(seed=settings.seed))
        args = ['run', *options, '--layers', 'speed', '--output', str(tmp_path)]
    else:
        monkeypatch.setattr(autobench, 'autobench', lambda **kw: seen.update(seed=kw['settings'].seed) or {})
        args = ['autobench', *options, '--models-dir', str(tmp_path), '--output', str(tmp_path / 'out')]
    assert cli.main(args) == 0
    captured = capsys.readouterr()
    if state == 'missing':
        assert 'UWAGA' in captured.err and str(path) in captured.err and 'ustaw' in captured.err.lower()
        assert 'sprawd' in captured.err.lower()
    else:
        assert 'nie odnaleziono' not in captured.err.lower()
    assert seen['seed'] == (13 if state == 'present' else 42)


def test_rzeczywisty_cli_sucha_proba_ostrzega_i_nie_uruchamia_modelu(tmp_path):
    models = tmp_path / 'models.yaml'
    models.write_text('models:\n  - name: fake\n', encoding='utf-8')
    missing = tmp_path / 'absent.yaml'
    env = {k:v for k,v in os.environ.items() if not k.startswith('BENCH_')}
    proc = subprocess.run([sys.executable, '-m', 'localbench', 'run', '--models-file', str(models),
                           '--settings-file', str(missing), '--layers', 'speed', '--dry-run'],
                          capture_output=True, text=True, timeout=zegar(40), env=env)
    assert proc.returncode == 0 and 'PLAN (dry-run)' in proc.stdout
    assert 'UWAGA' in proc.stderr and str(missing) in proc.stderr and 'ustaw' in proc.stderr.lower()
    assert not missing.exists()


def test_doctor_ostrzega_przed_wczytaniem_ustawien(tmp_path, monkeypatch, capsys):
    from localbench.config import ConfigError
    monkeypatch.setattr(cli, 'load_models', lambda _: [ModelConfig(name='fake')])
    def fail(_):
        raise ConfigError('fikcyjny błąd')
    monkeypatch.setattr(cli, 'load_settings', fail)
    missing = tmp_path / 'missing.yaml'
    assert cli.main(['doctor', '--settings-file', str(missing)]) == 2
    captured = capsys.readouterr()
    assert str(missing) in captured.err and 'UWAGA' in captured.err
    assert 'fikcyjny błąd' in captured.out


def test_sciezka_ze_znakiem_nowej_linii_wypisywana_bez_nowej_linii(tmp_path, capsys):
    from localbench.cli_types import _ostrzez_o_braku_ustawien
    path = str(tmp_path / 'fake\nline.yaml')
    _ostrzez_o_braku_ustawien(path)
    captured = capsys.readouterr()
    assert repr(path) in captured.err and path not in captured.err
    assert captured.err.count('\n') == 1
