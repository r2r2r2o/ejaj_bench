"""Własności syntetycznych porównań: nie walidują CI ani ocen rzeczywistych modeli."""
from copy import deepcopy
import random

import pytest

from localbench.scoring import weight_factor
from localbench.v3 import reporter


@pytest.mark.parametrize('case', range(20))
def test_przestawienie_rekordow_i_odwrocenie_pary(monkeypatch, case):
    # Mniejszy i stały budżet losowania to wyłącznie szybki test metamorficzny,
    # nie test produkcyjnej liczby próbek ani pokrycia CI.
    monkeypatch.setattr(reporter, 'BOOTSTRAP_REPS', 50)
    monkeypatch.setattr(reporter, 'MIN_BOOTSTRAP_TAIL', 1)
    rng = random.Random(843 + case)
    keys = ['basic-dodawanie', 'wiedza-stolice', 'mat-godzina', 'kod-fizzbuzz',
            'basic-sortowanie', 'crypto-dh', 'yaml-podstawy', 'rozum-ciag',
            'fikcyjny-nieznany-klucz']
    a, b = [], []
    for i, key in enumerate(keys):
        level = i % 6 + 1
        a.append({'key':key, 'level':level, 'score':rng.choice([0,.25,.5,.75,1])})
        b.append({'key':key, 'level':level, 'score':rng.choice([0,.25,.5,.75,1])})
    doc = {'models':[{'name':'A', 'quality':{'tasks':a}}, {'name':'B', 'quality':{'tasks':b}}]}
    before = deepcopy(doc)
    ref = reporter.comparison_report(doc, pair=('A','B'))
    assert doc == before and ref['dostepne']
    assert ref['parowanie']['pary'] == len(keys)
    assert ref['pary_nieznana_grupa'] >= 1
    weighted = 100*sum(weight_factor(x['level'])*(x['score']-y['score'])
                       for x,y in zip(a,b))/sum(weight_factor(x['level']) for x in a)
    assert ref['ogolem']['delta'] == pytest.approx(weighted, abs=.0051)
    perm = deepcopy(doc)
    rng.shuffle(perm['models'][0]['quality']['tasks'])
    rng.shuffle(perm['models'][1]['quality']['tasks'])
    rng.shuffle(perm['models'])
    changed = reporter.comparison_report(perm, pair=('A','B'))
    assert changed['ogolem'] == ref['ogolem']
    assert changed['grupy'] == ref['grupy']
    reversed_ = reporter.comparison_report(doc, pair=('B','A'))
    assert reversed_['ogolem']['delta'] == pytest.approx(-ref['ogolem']['delta'], abs=1e-9)
    assert reversed_['ogolem']['ci'] == pytest.approx(
        [-ref['ogolem']['ci'][1], -ref['ogolem']['ci'][0]], abs=.011)
    assert reversed_['ogolem']['publishable'] == ref['ogolem']['publishable']
    groups_f = {g['grupa']:g for g in ref['grupy']}
    groups_r = {g['grupa']:g for g in reversed_['grupy']}
    assert groups_f.keys() == groups_r.keys()
    for name in groups_f:
        f, r = groups_f[name], groups_r[name]
        assert r['n'] == f['n']
        assert r['delta'] == pytest.approx(-f['delta'], abs=1e-9)
        if f['n'] >= 2:
            assert r['ci'] == pytest.approx([-f['ci'][1], -f['ci'][0]], abs=.011)
        assert r['zakaz_rankingu'] == f['zakaz_rankingu']
