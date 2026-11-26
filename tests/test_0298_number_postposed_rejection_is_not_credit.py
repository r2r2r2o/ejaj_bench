"""test_0298_number_postposed_rejection_is_not_credit — wyodrębnione z tests/test_audit_numeric_rejection_variants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.util import has_asserted_number
import pytest

@pytest.mark.parametrize('fmt',[
    '{n} to wynik błędny. Poprawna odpowiedź: {w}.',
    '{n} jest wynikiem błędnym. Poprawna odpowiedź: {w}.',
    '{n} jest błędnym wynikiem. Poprawna odpowiedź: {w}.',
    'Poprawna odpowiedź: {w}, nie zaś {n}.',
])
def test_number_postposed_rejection_is_not_credit(fmt):
    text=fmt.format(n=43,w=44)
    assert not has_asserted_number(text,43)
    assert _evaluate(get_task('basic-dodawanie'),text)[0]==0

