"""test_0289_valid_result_after_earlier_wrong_answer — wyodrębnione z tests/test_audit_numeric_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer',[
 ('ds-kopiec-min','Kopiec: [1, 3, 8, 5] — poprzedni wynik jest błędny.'),
 ('ds-bst-przejscie','Pre-order: 50, 30, 20, 40, 70, 60, 80 (poprzedni wynik jest błędny).'),
])
def test_valid_result_after_earlier_wrong_answer(key,answer):
 assert _evaluate(get_task(key),answer)[0] == 1

