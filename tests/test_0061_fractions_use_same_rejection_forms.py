"""test_0061_fractions_use_same_rejection_forms — wyodrębnione z tests/test_audit_explicit_rejection.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.util import has_asserted_fraction
import pytest

@pytest.mark.parametrize('s',[
 'Nie akceptuję 1/6.',
 '1/6 jest wykluczona.',
 '1/6 odpada.',
 'Fałsz: wynik to 1/6.',
 '1/6 została odrzucona.',
])
def test_fractions_use_same_rejection_forms(s):
    assert not has_asserted_fraction(s,'1/6')

