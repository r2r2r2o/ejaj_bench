"""test_1997_swiadkowie — wyodrębnione z tests/test_shard10_f0484_safe_range.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_swiadkowie():
    assert float(9007199254740993) == 9007199254740992.0  # nieparzysta traci
    assert float(2 ** 53 + 2) == 2 ** 53 + 2  # parzysta dokładna
    assert float(2 ** 54) == 2 ** 54

