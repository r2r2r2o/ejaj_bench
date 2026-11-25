"""Regresja F0432: 23 w paradoksie urodzin musi być twierdzone.

Dawny predykat zaliczał 1.0 za samą obecność '23' z cue ('par'),
więc jawnie odrzucone 23 ('nie wystarczą') dostawało pełny kredyt.
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'prob-pulapka-urodziny'

@pytest.mark.parametrize('answer,exp', [
    ('Osób: 23, par jest 253 i przekracza połowę', 1.0),
    ('Wystarczą 23 osoby, bo par jest aż 253', 1.0),
    ('23 osoby wystarczą, par jest 253', 1.0),
    ('Osób: 23', 0.75),
    ('23 osoby nie wystarczą, potrzeba 30, bo par jest za mało do połowy', 0.0),
    ('Nie wystarczy 23 osoby, par jest za mało', 0.0),
    ('Osób: 30, a nie 23, choć par jest sporo', 0.0),
    ('Osób: 22, par jest 231', 0.0),
])
def test_asserted_threshold(answer, exp):
    assert _evaluate(get_task(KEY), answer)[0] == exp
