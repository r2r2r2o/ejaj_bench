"""Regresja F0440: statystyki pensji wiązane z etykietami.

Średnia 7600 i mediana 4000 muszą wystąpić przy własnych etykietach;
jawny swap daje 0 (labeled_pair_guard), samo uzasadnienie bez liczb
traci grupy liczbowe. Notacje '7 600' i '7,6 tys.' rozumiane.
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

T1 = 'stat-pulapka-srednia-mediana'
T2 = 'stat-h-srednia-a-mediana-dochnen'

def _swap_numbers(text):
    return text.replace('7600', 'TMP').replace('4000', '7600').replace('TMP', '4000')

@pytest.mark.parametrize('key', [T1, T2])
def test_reference_full_credit(key):
    t = get_task(key)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

@pytest.mark.parametrize('key', [T1, T2])
def test_swapped_statistics_zero(key):
    t = get_task(key)
    assert _evaluate(t, _swap_numbers(t.solution or t.expect or ''))[0] == 0.0

def test_rationale_without_numbers_loses_numeric_groups():
    t = get_task(T1)
    assert _evaluate(t, 'mediana lepiej opisuje typową pensję, średnią zawyża outlier')[0] == 0.5

@pytest.mark.parametrize('answer,exp', [
    ('Średnia 4,0 tys., mediana 7,6 tys., po posortowaniu wartość środkowa, odporna na skrajne', 0.0),
    ('Średnia 7,6 tys., mediana 4,0 tys., po posortowaniu wartość środkowa, odporna na skrajne', 1.0),
    ('Średnia 7 600, mediana 4 000, po posortowaniu wartość środkowa, odporna na skrajne', 1.0),
])
def test_thousand_notations(answer, exp):
    assert _evaluate(get_task(T2), answer)[0] == exp
