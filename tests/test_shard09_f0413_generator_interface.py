"""Regresja F0413: fixture fib sprawdza interfejs i dłuższy prefiks.

Sama 8-elementowa próbka przepuszczała skończoną listę i 8-elementowy
generator (oba 1.0). Po fixie: next() na wyniku (lista sypie się na braku
protokołu iteratora) + prefiks 20. isinstance() odpada — przez RPC rodzic
widzi proxy, nie generator.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-generator-fib'
FINITE_LIST = 'def fib():\n    return [0, 1, 1, 2, 3, 5, 8, 13]'
EIGHT_ONLY = 'def fib():\n    for x in [0, 1, 1, 2, 3, 5, 8, 13]:\n        yield x'

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0

def test_finite_list_rejected():
    assert _evaluate(get_task(KEY), FINITE_LIST)[0] == 0.0

def test_eight_only_generator_rejected():
    assert _evaluate(get_task(KEY), EIGHT_ONLY)[0] == 0.0
