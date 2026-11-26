"""test_1028_0177_sufficient_conditions_exhaustive_small_universe — wyodrębnione z tests/test_partial_stage.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_0177_sufficient_conditions_exhaustive_small_universe():
    universe = (0, 1, 2)
    sets = [set(v for bit, v in enumerate(universe) if mask & (1 << bit))
            for mask in range(1 << len(universe))]
    for a in sets:
        for b in sets:
            for c in sets:
                if not (a <= b and a <= c):
                    continue
                conditions = (a == b, b == c, b <= a, b <= c, b | c == c)
                if any(conditions):
                    assert b <= c

