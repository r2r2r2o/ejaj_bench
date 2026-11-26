"""test_1050_0015_readonly_sql_comments_and_authorization — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0015_readonly_sql_comments_and_authorization():
    from localbench.quality import _run_sql
    task = get_task('dane-sql-join')
    query = '-- Do not update or delete source data\n' + task.solution
    assert _evaluate(task, '```sql\n' + query + '\n```')[0] == 1
    assert _run_sql('DELETE FROM klienci RETURNING imie', task.sql_setup, [])["passed"] is False
    assert _run_sql('PRAGMA writable_schema = ON', task.sql_setup, [])["passed"] is False
    assert _run_sql("SELECT 'delete'", '', [('delete',)])["passed"] is True

