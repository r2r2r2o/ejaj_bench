"""Regresja F0434: ułamek i procent walidowane niezależnie + spójność.

Dawny kw-OR zaliczał '1/6, czyli 50%'. Obie reprezentacje dają 1.0,
jedna przy braku drugiej 0.5, jawny konflikt 0.0.
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'basic-prawd-kostka'

@pytest.mark.parametrize('answer,exp', [
    ('P = 1/6 = 16,7%', 1.0),
    ('1/6, czyli 16,7%', 1.0),
    ('2/12 = 16,67%', 1.0),
    ('P = 0,167 = 16,7%', 1.0),
    ('1/6 = 16,7%, nie 50%', 1.0),
    ('1/6, czyli 50%', 0.0),
    ('1/5 = 16,7%', 0.0),
    ('1/6', 0.5),
    ('16,7%', 0.5),
    ('0,167', 0.5),
    ('nie 1/6, lecz 16,7%', 0.5),
    ('50%', 0.0),
    ('1/5', 0.0),
    ('116,7%', 0.0),
])
def test_fraction_percent_consistency(answer, exp):
    assert _evaluate(get_task(KEY), answer)[0] == exp
