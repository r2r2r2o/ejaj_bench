"""test_1707_same_unit_reuses_but_separate_units_dont — wyodrębnione z tests/test_shard09_f0417_const_pooling.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_same_unit_reuses_but_separate_units_dont():
    ns: dict = {}
    exec('a = 257; b = 257', ns)
    assert ns['a'] is ns['b']
    exec('a = 257', ns)
    exec('b = 257', ns)
    assert ns['a'] is not ns['b']

