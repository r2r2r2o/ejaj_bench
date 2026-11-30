"""Fikcyjne wejścia odtwarzają błąd transportu i zapisany wynik jakości."""
import json
from pathlib import Path

import pytest
from localbench import cli


def _write(path: Path, record: dict, **quality):
    doc = {'models': [{'name': 'mock', 'quality': {'run_spec_id': 'synthetic',
           'planned_keys': ['key'], 'tasks': [{'key': 'key', 'domain': 'matematyka',
                                              'level': 1, **record}], **quality}}]}
    path.write_text(json.dumps(doc), encoding='utf-8')


@pytest.mark.parametrize('bad', [{}, {'score': None}, {'score': True},
                                 {'score': '0.5'}, {'score': -.01}, {'score': 1.01},
                                 {'score': 1.0, 'error': 'false'}])
def test_resume_odmawia_wadliwego_score_bez_nadpisania(tmp_path, monkeypatch, bad):
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    base, patch, out = (tmp_path / name for name in ('base.json', 'patch.json', 'out.json'))
    _write(base, {'error': True, 'detail': 'synthetic transport error'})
    _write(patch, bad)
    out.write_bytes(b'unchanged')
    assert cli.main(['resume', str(base), str(patch), '--out', str(out)]) == 2
    assert out.read_bytes() == b'unchanged'


def test_resume_zero_to_poprawna_ocena_a_nie_blad(tmp_path, monkeypatch):
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    base, patch, out = (tmp_path / name for name in ('base.json', 'patch.json', 'out.json'))
    _write(base, {'error': True})
    _write(patch, {'score': 0})
    assert cli.main(['resume', str(base), str(patch), '--out', str(out)]) == 0
    q = json.loads(out.read_bytes())['models'][0]['quality']
    assert q['coverage_pct'] == 100.0 and q['tasks'][0]['score'] == 0
    assert {'v3', 'v3_protocol', 'v3_interface_version'}.isdisjoint(q)


@pytest.mark.parametrize('patch_protocol', ['legacy-single-channel', 'two-channel-default', None])
def test_resume_nie_dopisuje_protokolu_z_env(tmp_path, monkeypatch, patch_protocol):
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    base, patch, out = (tmp_path / name for name in ('base.json', 'patch.json', 'out.json'))
    saved = {'protocol': 'legacy-single-channel'}
    _write(base, {'error': True}, v3=saved)
    _write(patch, {'score': .5}, **({'v3': {'protocol': patch_protocol}} if patch_protocol else {}))
    assert cli.main(['resume', str(base), str(patch), '--out', str(out)]) == 0
    q = json.loads(out.read_bytes())['models'][0]['quality']
    assert q.get('v3') == (saved if patch_protocol == saved['protocol'] else None)
    assert q.get('v3_protocol') == (patch_protocol if q.get('v3') else None)
