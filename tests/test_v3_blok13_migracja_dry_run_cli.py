"""Bezpieczny test dispatchera: kopia kodu ze stubami wszystkich akcji."""
from itertools import product
from pathlib import Path
import subprocess
import sys

import pytest

SOURCE = Path(__file__).resolve().parents[1] / 'tools' / 'v3_migracja.py'


@pytest.fixture
def isolated_cli(tmp_path):
    script = SOURCE.read_text(encoding='utf-8')
    marker = 'if __name__ == "__main__":'
    assert script.count(marker) == 1
    stub = '''\ndef init(): print("CALL init")\ndef manifest(): print("CALL manifest")\ndef run_block(*, dry_run=False): print("CALL run_block", dry_run)\ndef status(): print("CALL status")\n\n'''
    p = tmp_path / 'tools' / 'v3_migracja.py'
    p.parent.mkdir()
    p.write_text(script.replace(marker, stub + marker), encoding='utf-8')
    return p


def execute(cli, *args):
    import os
    env = {**os.environ, 'LOCALBENCH_NOTES': str(cli.parent)}
    return subprocess.run([sys.executable, str(cli), *args], text=True, capture_output=True,
                          timeout=10, env=env)


@pytest.mark.parametrize('write_flags', [('--init',), ('--manifest',), ('--init', '--manifest')])
def test_dry_run_wyklucza_zapis_przed_jakakolwiek_akcja(isolated_cli, write_flags):
    p = execute(isolated_cli, '--dry-run', *write_flags)
    assert p.returncode == 2
    assert p.stdout == ''
    assert 'dry-run' in p.stderr


@pytest.mark.parametrize(('args', 'calls'), [
    (('--dry-run',), ['CALL run_block True']),
    (('--dry-run', '--run-block'), ['CALL run_block True']),
    (('--dry-run', '--status'), ['CALL run_block True', 'CALL status']),
    (('--init', '--manifest'), ['CALL init', 'CALL manifest']),
    (('--run-block',), ['CALL run_block False']),
    ((), ['CALL status']),
])
def test_niepowiazane_tryby_maja_dawny_dispatch(isolated_cli, args, calls):
    p = execute(isolated_cli, *args)
    assert p.returncode == 0, p.stderr
    assert p.stdout.splitlines() == calls


@pytest.mark.parametrize('flags', list(product([False, True], repeat=5)))
def test_wszystkie_kombinacje_fikcyjnego_dispatchera(isolated_cli, flags):
    init, manifest, run, dry, status = flags
    names = ('--init', '--manifest', '--run-block', '--dry-run', '--status')
    p = execute(isolated_cli, *(name for name, enabled in zip(names, flags) if enabled))
    if dry and (init or manifest):
        assert p.returncode == 2 and p.stdout == ''
        return
    calls = []
    if init: calls.append('CALL init')
    if manifest: calls.append('CALL manifest')
    if dry: calls.append('CALL run_block True')
    elif run: calls.append('CALL run_block False')
    if status or not any(flags): calls.append('CALL status')
    assert p.returncode == 0, p.stderr
    assert p.stdout.splitlines() == calls
