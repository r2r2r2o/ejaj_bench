"""test_0296_fraction_helper_still_accepts_assertion — wyodrębnione z tests/test_audit_numeric_rejection_variants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.util import has_asserted_fraction
import pytest

@pytest.mark.parametrize('text',[
    'Wynik: 1/6.',
    '1/6 nie jest błędny.',
    'Błędna odpowiedź 1/7; wynik: 1/6.',
])
def test_fraction_helper_still_accepts_assertion(text):
    assert has_asserted_fraction(text,'1/6')

