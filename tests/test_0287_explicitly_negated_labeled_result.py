"""test_0287_explicitly_negated_labeled_result — wyodrębnione z tests/test_audit_numeric_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer',[
 ('ds-kopiec-min','Nie Kopiec: [1, 3, 8, 5] — to błędna odpowiedź.'),
 ('ds-bst-przejscie','Nie Pre-order: 50, 30, 20, 40, 70, 60, 80'),
])
def test_explicitly_negated_labeled_result(key,answer):
 assert _evaluate(get_task(key),answer)[0] == 0

