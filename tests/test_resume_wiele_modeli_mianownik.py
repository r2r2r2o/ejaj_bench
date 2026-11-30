"""Pokrycie planu po resume: aktualizacja dawnego testu samego ostrzeżenia."""
from copy import deepcopy
import json

import pytest
from localbench import cli, sandbox_stamp


def _model(name, key, plan):
    return {'name': name, 'quality': {'run_spec_id': 'id-' + name,
            'planned_keys': plan,
            'tasks': [{'key': key, 'score': 1.0, 'level': 1, 'domain': 'fake'}]}}


def _run(tmp_path, monkeypatch, capsys, models):
    base, patch, out = tmp_path / 'base.json', tmp_path / 'patch.json', tmp_path / 'out.json'
    data = {'models': deepcopy(models)}
    base.write_text(json.dumps(data), encoding='utf-8')
    patch.write_text(json.dumps(data), encoding='utf-8')
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    rc = cli.main(['resume', str(base), str(patch), '--out', str(out), '--allow-legacy'])
    printed = capsys.readouterr().out
    return rc, json.loads(out.read_text(encoding='utf-8')) if out.exists() else None, printed


def test_kazdy_model_ma_wlasny_mianownik(tmp_path, monkeypatch, capsys):
    models = [_model('A', 'a', ['a']), _model('B', 'b', ['b', 'private1']),
              _model('C', 'c', ['c', 'private2', 'private3'])]
    rc, result, text = _run(tmp_path, monkeypatch, capsys, models)
    assert rc == 0
    assert [m['quality']['coverage_pct'] for m in result['models']] == [100, 50, 33.33]
    assert all(m['quality']['coverage_policy']['version'] == 'declared-plan-v1'
               for m in result['models'])


@pytest.mark.parametrize('plan', [None, ['b','b'], ['b', None], []])
def test_niewiarygodny_plan_odmowa_calego_pliku(plan, tmp_path, monkeypatch, capsys):
    models = [_model('A', 'a', ['a']), _model('B', 'b', plan)]
    rc, result, text = _run(tmp_path, monkeypatch, capsys, models)
    assert rc == 2 and result is None and 'BŁĄD' in text


@pytest.mark.parametrize('plan,expected,disagreement', [
    (['a'], 0, True), (['a'], 1, False), (['a'], True, False),
    (['a'], -1, False), (['a'], '2', False), (['a'], None, False),
    (['a', 'a'], 1, False), (['a', ''], 1, False),
    (['a', []], 1, False), ([], 1, False), (None, 1, False),
])
def test_wewnetrzny_predykat_granice(plan, expected, disagreement):
    assert cli._mianownik_niezgodny_z_planem({'planned_keys': plan, 'expected_tasks': expected}) is disagreement
