"""test_1733_unconditional_double_mod_overflows — wyodrębnione z tests/test_shard09_f0425_modulo_overflow.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_unconditional_double_mod_overflows():
    size, h = 2**31 - 1, 2**31 - 2
    r = h % size
    assert r + size > 2**31 - 1

