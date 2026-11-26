"""test_0295_valid_asserted_number_is_not_mistaken_for_rejection — wyodrębnione z tests/test_audit_numeric_rejection_variants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.util import has_asserted_number
import pytest

@pytest.mark.parametrize('text',[
    'Wynik: 43.',
    'Nie 44, lecz 43.',
    '43 nie jest błędny.',
    '43 nie jest zły.',
    '43 nie jest niepoprawny.',
    '43 nie jest fałszywy.',
    'Wynik: 43. Odrzucam wartość 44.',
    'Wynik: 43. Niepoprawny wynik to 44.',
    'Niepoprawna odpowiedź: 44. Wynik: 43.',
    'Wynik: 43. Wynik 44 odrzucono.',
    'Wynik: 43. Nie może to być 44.',
    'Błędna odpowiedź 44; wynik: 43.',
    'Wynik: 43. Odrzucono odpowiedź 44.',
])
def test_valid_asserted_number_is_not_mistaken_for_rejection(text):
    assert has_asserted_number(text,43)
    assert _evaluate(get_task('basic-dodawanie'),text)[0]==1

