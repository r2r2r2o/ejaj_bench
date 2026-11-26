"""test_0060_negated_rejection_or_other_value_does_not_reject_target — wyodrębnione z tests/test_audit_explicit_rejection.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.util import has_asserted_number
import pytest

@pytest.mark.parametrize('s',[
 '43 nie jest wykluczone.',
 '43 nie jest błędne.',
 'Nie fałsz: wynik to 43.',
 'Nie akceptuję 43 jako błędnej odpowiedzi.',
 'Nie akceptuję wartości 43 jako niepoprawnego wyniku.',
 'Nie odrzucam 43.',
 '43 nie odpada.',
 '43 nie została odrzucona.',
 'Fałsz: wynik to 44. Poprawny wynik: 43.',
 'Wartość 44 została odrzucona. Poprawny wynik: 43.',
])
def test_negated_rejection_or_other_value_does_not_reject_target(s):
    assert has_asserted_number(s,43)

