"""test_0300_number_with_qualified_explicit_rejection — wyodrębnione z tests/test_audit_numeric_rejection_variants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.util import has_asserted_number
import pytest

@pytest.mark.parametrize('text',[
 'Nieprawda, że wynik to 43. Wynik to 44.',
 'Fałsz, że wynik to 43. Wynik to 44.',
 'Nie jest prawdą, że wynik to 43. Wynik to 44.',
 'Wynik nie wynosi 43, lecz 44.',
 'Wynik to nie jest 43, tylko 44.',
])
def test_number_with_qualified_explicit_rejection(text):
    assert not has_asserted_number(text,43)
    assert _evaluate(get_task('basic-dodawanie'),text)[0]==0

