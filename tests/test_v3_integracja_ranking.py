"""Raport historyczny można odczytać bez ogłaszania zwycięzcy."""
from copy import deepcopy

from localbench.report import render_markdown
from localbench.v3 import reporter


def _legacy_doc():
    def model(name, scores):
        tasks = [dict(key=f'k{i}', level=2, score=value) for i, value in enumerate(scores)]
        return {'name': name, 'quality': {'tasks': tasks, 'coverage_pct': 100.0,
                                        'pct': 100 * sum(scores) / len(scores)}}
    return {'meta': {'merge_identity': {'status': 'verified'}},
            'models': [model('A', [.8, .9, .8, .9]), model('B', [.2] * 4)]}


def test_historyczne_wyniki_sa_opisowe_mimo_verified(monkeypatch):
    monkeypatch.setattr(reporter, 'BOOTSTRAP_REPS', 100)
    doc = _legacy_doc()
    result = reporter.comparison_report(doc)
    assert result['dostepne'] and result['ogolem']['delta'] == 65.0
    assert result['ogolem']['statistical_gate_passed'] is True
    assert result['ogolem']['publishable'] is False
    assert all(not g['publishable'] for g in result['grupy'])
    md = render_markdown(doc, comparison_precomputed=result)
    assert 'tylko opisowe' in md
    assert 'Najlepsza jakość ogólna' not in md


def test_raport_nie_promuje_zapisanego_historycznego_werdyktu():
    doc = _legacy_doc()
    old = deepcopy(reporter.comparison_report(doc))
    old['ogolem']['publishable'] = True
    for group in old['grupy']:
        group['publishable'] = True
    md = reporter.comparison_markdown(doc, precomputed=old)
    assert ' | tak | ' not in md
    assert 'tylko opisowe' in md
