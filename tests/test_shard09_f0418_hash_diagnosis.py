"""Regresja F0418: TypeError przy wstawianiu i hash liczony wielokrotnie.

Klasa z samym __eq__ jest niehashowalna (wstawienie → TypeError), więc
stary scenariusz „wstawiono k1" był niewykonalny — prompt rozdziela
diagnozę TypeError od wariantu z niespójnym hashem. Hash jest liczony
przy wstawieniu, przynależności i odczycie, nie „raz przy wstawieniu".
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-u-eq-bez-hash'

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0
    assert 'raz przy wstawieniu' not in (t.solution or '')

def test_eq_only_insertion_raises_typeerror():
    class Eq:
        def __init__(self, v): self.v = v
        def __eq__(self, o): return isinstance(o, Eq) and self.v == o.v
    try:
        {Eq(1): 'x'}
    except TypeError:
        pass
    else:
        raise AssertionError('wstawienie klasy z samym __eq__ powinno rzucić TypeError')

def test_hash_computed_on_insert_membership_and_get():
    calls = []
    class H:
        def __init__(self, v): self.v = v
        def __eq__(self, o): return isinstance(o, H) and self.v == o.v
        def __hash__(self): calls.append(1); return hash(self.v)
    k1, k2 = H(1), H(1)
    d = {k1: 'x'}
    n_insert = len(calls)
    assert k2 in d
    n_member = len(calls)
    assert d[k2] == 'x'
    n_get = len(calls)
    assert n_insert >= 1 and n_member > n_insert and n_get > n_member

def test_prompt_separates_typeerror_from_bad_hash():
    assert 'TypeError' in (get_task(KEY).prompt or '')
