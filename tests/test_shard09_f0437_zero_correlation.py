"""Regresja F0437: tezy prob-zero-jedynka i stat-korelacja były zbyt wąskie.

Wzorzec wymagał dosłownych fraz; poprawne parafrazy (singleton / zero-lecz-możliwe /
zbiór-pusty-miara; silny związek dodatni / nie przyczyna / upał) dostawały 0.0–0.33.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

ZERO = 'prob-zero-jedynka'
CORR = 'stat-korelacja'
PASS = 2 / 3


def test_zero_reference_full_credit():
    t = get_task(ZERO)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_zero_prompt_partial():
    assert _evaluate(get_task(ZERO), get_task(ZERO).prompt or '')[0] < PASS


def test_zero_valid_paraphrase_full_credit():
    valid = ('W rozkładzie ciągłym singleton ma miarę zero, więc konkretna wartość ma '
             'prawdopodobieństwo 0, choć jest możliwa — zero prawdopodobieństwa to nie '
             'niemożliwość. Tylko zbiór pusty jest niemożliwy w sensie miary.')
    assert _evaluate(get_task(ZERO), valid)[0] == 1.0


def test_corr_reference_full_credit():
    t = get_task(CORR)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_corr_prompt_zero():
    assert _evaluate(get_task(CORR), get_task(CORR).prompt or '')[0] == 0.0


def test_corr_valid_paraphrase_full_credit():
    valid = ('Widać silny dodatni związek liniowy, co nie dowodzi przyczynowości. '
             'Upał napędza zarówno sprzedaż lodów, jak i liczbę kąpieli, a zatem i utonięcia.')
    assert _evaluate(get_task(CORR), valid)[0] == 1.0
