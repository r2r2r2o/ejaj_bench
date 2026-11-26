"""test_1746_ruin_formula_witness — wyodrębnione z tests/test_shard09_f0428_gambler_ruin.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_ruin_formula_witness():
    r = 0.55 / 0.45
    assert abs((1 - r**10) / (1 - r**20) - 0.1185) < 1e-3

