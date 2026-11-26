"""test_1711_eq_only_insertion_raises_typeerror — wyodrębnione z tests/test_shard09_f0418_hash_diagnosis.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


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

