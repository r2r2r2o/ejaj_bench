"""Regresja: diagnostyka nie nadpisuje współdzielonych nazw tymczasowych."""
from pathlib import Path
import os
import shutil
import subprocess

import pytest

pytestmark = pytest.mark.skipif(
    os.name != 'posix' or not shutil.which('bash'), reason='test skryptu bash na POSIX'
)


def _exe(path, text):
    path.write_text('#!/bin/sh\n' + text, encoding='utf-8')
    path.chmod(0o755)


def _srodowisko(tmp_path, *, compiler_status=0, compiler_present=True, mktemp_fail=False):
    root = tmp_path / 'repo'
    tools = root / 'tools'
    fakebin = tmp_path / 'bin'
    scratch = tmp_path / 'scratch z odstępem'
    compiler = tools / 'kotlinc' / 'bin' / 'kotlinc'
    compiler.parent.mkdir(parents=True)
    (tools / 'pg' / 'node_modules' / '@electric-sql' / 'pglite').mkdir(parents=True)
    fakebin.mkdir()
    scratch.mkdir()
    source = Path(__file__).resolve().parents[1] / 'tools' / 'sprawdz_toolchainy.sh'
    script = tools / source.name
    # Tylko w starej wersji, dla bezpiecznej próby red: fikcyjne nazwy
    # zastępują twarde ścieżki, nie dotykamy rzeczywistych /tmp/_lb_k.*.
    script.write_text(source.read_text(encoding='utf-8').replace('/tmp/_lb_k', str(scratch / '_lb_k')), encoding='utf-8')
    source_sentinel = scratch / '_lb_k.kt'
    source_sentinel.write_text('DO NOT CHANGE', encoding='utf-8')
    target = tmp_path / 'cel symlinku.txt'
    target.write_text('DO NOT CHANGE', encoding='utf-8')
    jar_sentinel = scratch / '_lb_k.jar'
    jar_sentinel.symlink_to(target)
    compiler_log = tmp_path / 'compiler.log'
    if compiler_present:
        _exe(compiler, 'printf "%s\\n" "$@" > "$TEST_COMPILER_LOG"\n'
             'test -f "$1" || exit 8\n'
             'test "$3" = -d || exit 9\n'
             ': > "$4"\n'
             f'exit {compiler_status}\n')
    _exe(fakebin / 'java', 'test "$1" = -jar && test -f "$2"\n')
    _exe(fakebin / 'node', 'echo \'{"ok":true}\'\n')
    if mktemp_fail:
        _exe(fakebin / 'mktemp', 'exit 1\n')
    env = {**os.environ, 'PATH': f'{fakebin}:/usr/bin:/bin',
           'TMPDIR': str(scratch), 'TEST_COMPILER_LOG': str(compiler_log)}
    return root, script, scratch, source_sentinel, jar_sentinel, target, compiler_log, env


@pytest.mark.parametrize('compiler_status', [0, 1])
def test_kotlin_uzywa_prywatnego_katalogu_i_sprzata(tmp_path, compiler_status):
    root, script, scratch, source_sentinel, jar_sentinel, target, log, env = _srodowisko(
        tmp_path, compiler_status=compiler_status)
    completed = subprocess.run(['bash', str(script)], cwd=root, env=env,
                               capture_output=True, text=True, timeout=15)
    assert completed.returncode == 0  # historyczny kontrakt skryptu
    assert ('OK - kompiluje' in completed.stdout) == (compiler_status == 0)
    args = log.read_text(encoding='utf-8').splitlines()
    assert Path(args[0]).parent.parent == scratch
    assert Path(args[0]).name == 'probe.kt'
    assert Path(args[3]).name == 'probe.jar'
    assert source_sentinel.read_text(encoding='utf-8') == 'DO NOT CHANGE'
    assert jar_sentinel.is_symlink() and target.read_text(encoding='utf-8') == 'DO NOT CHANGE'
    assert set(scratch.iterdir()) == {source_sentinel, jar_sentinel}


def test_awaria_javy_rowniez_sprzata(tmp_path):
    root, script, scratch, src, jar, target, log, env = _srodowisko(tmp_path)
    _exe(tmp_path / 'bin' / 'java', 'exit 1\n')
    completed = subprocess.run(['bash', str(script)], cwd=root, env=env,
                               capture_output=True, text=True, timeout=15)
    assert completed.returncode == 0 and 'BŁĄD - plik jest' in completed.stdout
    assert log.exists()
    assert src.read_text(encoding='utf-8') == 'DO NOT CHANGE'
    assert jar.is_symlink() and target.read_text(encoding='utf-8') == 'DO NOT CHANGE'
    assert set(scratch.iterdir()) == {src, jar}


def test_blad_mktemp_bez_fallbacku_i_uruchomienia_kompilatora(tmp_path):
    root, script, scratch, src, jar, target, log, env = _srodowisko(tmp_path, mktemp_fail=True)
    completed = subprocess.run(['bash', str(script)], cwd=root, env=env,
                               capture_output=True, text=True, timeout=15)
    assert completed.returncode == 0  # istniejący kod wyjścia to nie sygnał gotowości
    assert 'nie można utworzyć prywatnego katalogu' in completed.stdout
    assert not log.exists()
    assert src.read_text(encoding='utf-8') == 'DO NOT CHANGE'
    assert jar.is_symlink() and target.read_text(encoding='utf-8') == 'DO NOT CHANGE'
    assert set(scratch.iterdir()) == {src, jar}


def test_brak_kotlina_nie_usuwa_cudzych_plikow(tmp_path):
    root, script, scratch, src, jar, target, log, env = _srodowisko(tmp_path, compiler_present=False)
    completed = subprocess.run(['bash', str(script)], cwd=root, env=env,
                               capture_output=True, text=True, timeout=15)
    assert completed.returncode == 0 and 'brak - uruchom' in completed.stdout
    assert not log.exists()
    assert src.read_text(encoding='utf-8') == 'DO NOT CHANGE'
    assert jar.is_symlink() and target.read_text(encoding='utf-8') == 'DO NOT CHANGE'
    assert set(scratch.iterdir()) == {src, jar}
