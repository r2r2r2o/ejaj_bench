"""Regresja F0426: posterior maszyny B to 10/13, nie 2/13.

0,006 + 0,02 = 0,026 (wzorzec dzielił przez 0,032); 0,02/0,026 = 10/13.
Skonfigurowany cel 2/13 premiował błędną odpowiedź, a poprawną zerował.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'prob-bayes-maszyny'

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_correct_posterior_accepted():
    t = get_task(KEY)
    assert _evaluate(t, 'P(B|wadliwa) = 10/13')[0] == 1.0
    assert _evaluate(t, 'P(B|wadliwa) = 20/26')[0] == 1.0
    assert _evaluate(t, 'P(B|wadliwa) = 0,7692')[0] == 1.0

def test_wrong_configured_posterior_rejected():
    assert _evaluate(get_task(KEY), 'P(B|wadliwa) = 2/13')[0] == 0.0

def test_counting_witness():
    assert 0.4 * 0.05 / (0.6 * 0.01 + 0.4 * 0.05) == 10 / 13
