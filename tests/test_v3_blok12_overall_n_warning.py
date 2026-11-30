"""Ostrzeżenie o małej próbie, bez zmiany historycznej bramki rankingu."""
from localbench.tasks import TASKS
from localbench.v3.reporter import comparison_report,comparison_markdown,MIN_GROUP_N


def doc(n):
    tasks=TASKS[:n]
    a=[{'key':t.key,'level':t.level,'score':.4 if i%2==0 else 1.} for i,t in enumerate(tasks)]
    b=[{'key':t.key,'level':t.level,'score':.2} for t in tasks]
    return {'models':[{'name':'A','quality':{'tasks':a}},{'name':'B','quality':{'tasks':b}}]}


def test_two_pairs_can_pass_existing_gate_but_get_explicit_warning():
    d=doc(2);r=comparison_report(d)
    assert r['ogolem']['n']==2 and r['ogolem']['statistical_gate_passed'] is True
    assert r['ogolem']['publishable'] is False
    assert r['ostrzezenie_male_n'] and 'nie zmienia' in r['ostrzezenie_male_n']
    assert 'mała próba' in comparison_markdown(d,precomputed=r).lower()
    old=dict(r);old.pop('ostrzezenie_male_n')
    assert 'mała próba' in comparison_markdown(d,precomputed=old).lower()


def test_threshold_is_only_diagnostic_and_not_guarantee():
    d=doc(MIN_GROUP_N);r=comparison_report(d)
    assert r['ogolem']['n']==MIN_GROUP_N and r['ostrzezenie_male_n'] is None
    md=comparison_markdown(d,precomputed=r)
    assert 'nie gwarantuje' in md


def test_malformed_or_missing_n_is_unknown_not_false_assurance():
    from localbench.v3.reporter import _uwaga_liczebnosc
    for bad in (None, True, -1, '60', 60.0):
        assert 'nieznana' in _uwaga_liczebnosc(bad).lower()
        assert 'przekroczenie' not in _uwaga_liczebnosc(bad).lower()
