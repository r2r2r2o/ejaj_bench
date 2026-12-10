"""Granice parsera w resume/merge; fikcyjne pliki i prawdziwy CLI."""
import json
import os
import subprocess
import sys

import pytest
from proc_zegar import zegar


@pytest.mark.parametrize('command, bad_slot', [('resume', 'base'), ('resume', 'patch'),
                                               ('merge', 'first'), ('merge', 'second')])
@pytest.mark.parametrize('kind', ['deep', 'huge_int'])
def test_blad_dekodera_wskazuje_wejscie_bez_zapisu(tmp_path, command, bad_slot, kind):
    good = tmp_path / 'good.json'
    bad = tmp_path / 'bad.json'
    good.write_text(json.dumps({'models': [{'name': 'fake', 'quality': {
        'run_spec_id': 'fake-id', 'planned_keys': ['k'], 'tasks': [
        {'key': 'k', 'domain': 'x', 'level': 1, 'score': 1}]}}]}), encoding='utf-8')
    if kind == 'deep':
        payload = '{"models":[],"nested":' + '[' * 12000 + '0' + ']' * 12000 + '}'
    else:
        payload = '{"models":[],"nested":' + '7' * 5000 + '}'
    bad.write_text(payload, encoding='utf-8')
    out, report = tmp_path / 'result.json', tmp_path / 'result.md'
    out.write_text('JSON_SENTINEL', encoding='utf-8')
    report.write_text('MD_SENTINEL', encoding='utf-8')
    first, second = (bad, good) if bad_slot in ('base', 'first') else (good, bad)
    if command == 'resume':
        args = ['resume', str(first), str(second), '--out', str(out), '--report', str(report)]
    else:
        args = ['merge', str(first), str(second), '--allow-legacy', '--out', str(report), '--json-out', str(out)]
    env = {**os.environ, 'PYTHONINTMAXSTRDIGITS': '4300'}
    p = subprocess.run([sys.executable, '-m', 'localbench', *args], env=env, capture_output=True,
                       text=True, timeout=zegar(40))
    assert p.returncode == 2, (p.stdout, p.stderr[-500:])
    assert str(bad) in p.stdout and 'BŁĄD' in p.stdout
    assert 'Traceback' not in p.stderr and '7' * 100 not in p.stdout
    assert out.read_text(encoding='utf-8') == 'JSON_SENTINEL'
    assert report.read_text(encoding='utf-8') == 'MD_SENTINEL'
    assert bad.read_text(encoding='utf-8') == payload
