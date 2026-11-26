"""test_1763_symmetry_witness — wyodrębnione z tests/test_shard09_f0436_scaled_support.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_symmetry_witness():
    # E[X]=E[X^3]=0 dla symetrycznej trójki przy równych p-stwach (dowolne a).
    for a in (1, 2, 0.5):
        xs = [-a, 0.0, a]
        assert sum(xs) / 3 == 0.0
        assert abs(sum(x ** 3 for x in xs) / 3) < 1e-12

