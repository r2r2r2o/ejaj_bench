"""test_0302_negated_rejection_is_not_itself_an_explicit_rejection — wyodrębnione z tests/test_audit_numeric_rejection_variants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.util import has_asserted_fraction, has_asserted_number
import pytest

@pytest.mark.parametrize('verb',['odrzucam','odrzucamy','odrzucono','wykluczam','wykluczamy','wykluczono'])
@pytest.mark.parametrize('noun',['',' wynik',' wartość',' odpowiedź'])
def test_negated_rejection_is_not_itself_an_explicit_rejection(verb,noun):
    # This helper only distinguishes explicit rejection from a non-rejected
    # mention; "not ruling out" is not a semantic proof that a value is right.
    assert has_asserted_number(f'Nie {verb}{noun} 43.',43)
    assert has_asserted_fraction(f'Nie {verb}{noun} 1/6.','1/6')
    assert not has_asserted_number(f'{verb}{noun} 43.',43)
    assert not has_asserted_fraction(f'{verb}{noun} 1/6.','1/6')

