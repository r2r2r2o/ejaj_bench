"""test_0513_json_rejects_cosmetic_changes_duplicates_and_open_gate — wyodrębnione z tests/test_benchmark_answer_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


JSON = 'llm-json-out'


MASK = 'Maskuj tokeny, które naruszałyby gramatykę JSON podczas dekodowania.'


GUIDE = 'W poleceniu każ zwrócić wyłącznie obiekt JSON i pokaż przykładowy obiekt.'


GATE = 'Przepuść wyjście przez parser JSON; odrzuć odpowiedź, jeśli parsowanie się nie powiedzie.'


@pytest.mark.parametrize('lines', [
    ('Wymagaj gramatyki polskiej i ortografii.', GUIDE, GATE),
    ('Ogranicz liczbę słów i znaków.', GUIDE, 'Próbuj ponownie bez sprawdzania odpowiedzi.'),
    (MASK, 'Użyj GBNF do ograniczenia generacji do JSON-a.', GUIDE),
    (GUIDE, MASK, GATE),
    (MASK, GUIDE, 'Parsuj JSON i zwróć oryginał także po błędzie.'),
    ('Nie ograniczaj tokenów do gramatyki JSON.', GUIDE, GATE),
])
def test_json_rejects_cosmetic_changes_duplicates_and_open_gate(lines):
    assert grade(JSON, '\n'.join(lines)) < PASS_THRESHOLD

