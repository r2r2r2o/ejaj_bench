"""Wyjściowe domeny nie mogą wytworzyć powtarzających się kluczy JSON."""
import json
import subprocess
import sys

import pytest
from proc_zegar import zegar


@pytest.mark.parametrize('with_report', [False, True])
def test_kolizja_tekstowej_i_liczbowej_domeny_przed_zapisem(tmp_path, with_report):
    q = {'run_spec_id': 'fake', 'planned_keys': ['a', 'b'], 'tasks': [
        {'key': 'a', 'domain': 1, 'level': 1, 'score': 1},
        {'key': 'b', 'domain': '1', 'level': 1, 'score': 1}]}
    doc = {'models': [{'name': 'm', 'quality': q}]}
    base, patch, out, report = [tmp_path / n for n in ('base.json', 'patch.json', 'out.json', 'report.md')]
    base.write_text(json.dumps(doc)); patch.write_text(json.dumps(doc))
    out.write_text('JSON_SAFE'); report.write_text('MD_SAFE')
    args = [sys.executable, '-m', 'localbench', 'resume', str(base), str(patch), '--out', str(out)]
    if with_report:
        args += ['--report', str(report)]
    proc = subprocess.run(args, capture_output=True, text=True, timeout=30)
    assert proc.returncode == 2, (proc.stdout, proc.stderr)
    assert 'BŁĄD' in proc.stdout and 'Traceback' not in proc.stderr
    assert out.read_text() == 'JSON_SAFE' and report.read_text() == 'MD_SAFE'


@pytest.mark.parametrize('numeric,textual', [(1, '1'), (1.0, '1.0'), (True, 'true'),
                                             (float('inf'), 'Infinity')])
def test_kolizje_kodera_sa_wykrywane(numeric, textual):
    from localbench.resume_coverage import validate_score_aggregates
    entries = {numeric: {'score': 1, 'max': 1, 'pct': 100},
               textual: {'score': 1, 'max': 1, 'pct': 100}}
    with pytest.raises(ValueError, match='kolizja kluczy'):
        validate_score_aggregates({'by_domain': entries}, 'm')


def test_rozne_klucze_i_brak_zmiany_punktow():
    from localbench.resume_coverage import validate_score_aggregates
    entries = {1: {'score': 0.5, 'max': 1, 'pct': 50},
               '2': {'score': 1, 'max': 1, 'pct': 100}}
    data = {'score': 1.5, 'max': 2, 'pct': 75, 'by_domain': entries}
    before = json.dumps(data)
    validate_score_aggregates(data, 'm')
    assert json.dumps(data) == before


def test_kolizja_domen_drugiego_modelu_odmowa_calego_scalenia(tmp_path):
    q1 = {'run_spec_id': 'spec-a', 'planned_keys': ['a'], 'tasks': [
        {'key': 'a', 'domain': 'normalna', 'level': 1, 'score': 0.5}]}
    q2 = {'run_spec_id': 'spec-b', 'planned_keys': ['b', 'c'], 'tasks': [
        {'key': 'b', 'domain': 1, 'level': 1, 'score': 1},
        {'key': 'c', 'domain': '1', 'level': 1, 'score': 0.5}]}
    doc = {'models': [{'name': 'A', 'quality': q1}, {'name': 'B', 'quality': q2}]}
    b, p, out = [tmp_path / n for n in ('base.json', 'patch.json', 'out.json')]
    b.write_text(json.dumps(doc)); p.write_text(json.dumps(doc)); out.write_text('SAFE')
    proc = subprocess.run([sys.executable, '-m', 'localbench', 'resume', str(b), str(p),
                           '--out', str(out)], capture_output=True, text=True, timeout=zegar(30))
    assert proc.returncode == 2 and 'kolizja kluczy' in proc.stdout
    assert 'Traceback' not in proc.stderr and out.read_text() == 'SAFE'
