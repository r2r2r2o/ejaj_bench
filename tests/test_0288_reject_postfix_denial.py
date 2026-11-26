"""test_0288_reject_postfix_denial — wyodrębnione z tests/test_audit_numeric_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer',[
 ('ds-kopiec-min','Kopiec: [1, 3, 8, 5] — ten wynik jest błędny.'),
 ('ds-bst-przejscie','Pre-order: 50, 30, 20, 40, 70, 60, 80 (ten wynik jest błędny).'),
])
def test_reject_postfix_denial(key,answer):
 assert _evaluate(get_task(key),answer)[0] == 0

