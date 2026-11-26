"""test_1734_conditional_addition_stays_in_range — wyodrębnione z tests/test_shard09_f0425_modulo_overflow.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_conditional_addition_stays_in_range():
    assert 0 <= -3 + 4 < 4

