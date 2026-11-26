"""test_1797_numbers_witness — wyodrębnione z tests/test_shard09_f0444_berkeley.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_numbers_witness():
    assert 60 / 100 > 25 / 50 and 40 / 100 > 5 / 50
    assert abs(65 / 150 - 0.4333) < 1e-3

