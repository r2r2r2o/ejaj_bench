"""test_0299_number_postposed_double_negation_still_positive — wyodrębnione z tests/test_audit_numeric_rejection_variants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.util import has_asserted_number
import pytest

@pytest.mark.parametrize('text',[
    '43 nie jest błędnym wynikiem.',
    '43 nie jest wynikiem błędnym.',
    'Nie 44, lecz 43.',
])
def test_number_postposed_double_negation_still_positive(text):
    assert has_asserted_number(text,43)
    assert _evaluate(get_task('basic-dodawanie'),text)[0]==1

