"""test_1881_swiadek_lambda — wyodrębnione z tests/test_shard10_f0461_congruence_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_swiadek_lambda():
    # d = 43 spełnia kongruencję względem λ, ale NIE względem φ.
    assert (7 * 43) % 60 == 1
    assert (7 * 43) % 120 != 1
    assert (7 * 103) % 120 == 1

