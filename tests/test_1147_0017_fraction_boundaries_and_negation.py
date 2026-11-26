"""test_1147_0017_fraction_boundaries_and_negation — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_0017_fraction_boundaries_and_negation():
    from localbench.util import has_asserted_fraction
    assert not has_asserted_fraction('nie 1 / 4', '1/4')
    assert not has_asserted_fraction('1/4 to błędny wynik', '1/4')
    assert not has_asserted_fraction('11/40', '1/4')
    assert not has_asserted_fraction('-1/4', '1/4')
    assert has_asserted_fraction('nie 1/3, lecz 1 / 4', '1/4')

