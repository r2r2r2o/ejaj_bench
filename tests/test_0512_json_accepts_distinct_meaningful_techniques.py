"""test_0512_json_accepts_distinct_meaningful_techniques — wyodrębnione z tests/test_benchmark_answer_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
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


ENCODE = 'Zbuduj po stronie aplikacji obiekt z danych modelu i użyj JSON.stringify zamiast sklejać tekst.'


@pytest.mark.parametrize('lines', [
    (MASK, GUIDE, GATE),
    (ENCODE, GATE, GUIDE),
    (GATE, MASK, ENCODE),
    ('Dekoder dopuszcza tylko tokeny zgodne ze schematem JSON.',
     'Użyj json.loads i ponów generację po błędzie.',
     'W prompcie pokaż przykład poprawnego JSON-a bez dodatkowej narracji.'),
])
def test_json_accepts_distinct_meaningful_techniques(lines):
    assert grade(JSON, '\n'.join(lines)) == 1.0

