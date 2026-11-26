"""test_1793_se_witness — wyodrębnione z tests/test_shard09_f0443_ab_difference.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import math

def test_se_witness():
    se = math.sqrt(0.1 * 0.9 / 1000 + 0.105 * 0.895 / 1000)
    assert abs(se * 100 - 1.356) < 0.01
    assert (0.005 - 1.96 * se) < 0 < (0.005 + 1.96 * se)

