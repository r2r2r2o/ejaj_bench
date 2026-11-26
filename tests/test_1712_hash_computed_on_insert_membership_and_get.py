"""test_1712_hash_computed_on_insert_membership_and_get — wyodrębnione z tests/test_shard09_f0418_hash_diagnosis.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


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

