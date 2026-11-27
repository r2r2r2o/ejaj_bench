"""test_1231_0196_postgres_aliases_and_integer_type — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
pytestmark = [pytest.mark.toolchain]

def test_0196_postgres_aliases_and_integer_type():
    task = get_task('pg-typ-jsonb')
    def grade(query):
        return _evaluate(task, '```sql\n' + query + '\n```')[0]
    assert grade(task.solution) == 1
    assert grade("SELECT dane->>'typ' AS wrong_typ, (dane->>'czas')::int AS czas FROM zdarzenia") == 0
    assert grade("SELECT dane->>'typ' AS typ, dane->>'czas' AS czas FROM zdarzenia") == 0
    assert grade("SELECT dane->>'typ' AS wrong_typ, dane->>'czas' AS wrong_czas FROM zdarzenia") == 0
    assert grade("SELECT dane->>'typ' AS typ, (dane->>'czas')::bigint AS czas FROM zdarzenia") == 1

