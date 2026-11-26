"""test_0062_fraction_rejection_of_wrong_classification_is_not_rejection_of_value — wyodrębnione z tests/test_audit_explicit_rejection.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.util import has_asserted_fraction

def test_fraction_rejection_of_wrong_classification_is_not_rejection_of_value():
    assert has_asserted_fraction('Nie akceptuję 1/6 jako błędnej odpowiedzi.','1/6')

