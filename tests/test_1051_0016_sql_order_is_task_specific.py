"""test_1051_0016_sql_order_is_task_specific — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0016_sql_order_is_task_specific():
    from localbench.quality import _run_sql
    task = get_task('dane-sql-join')
    query = 'SELECT * FROM (' + task.solution.rstrip(';') + ') AS audit_order ORDER BY 1 DESC'
    assert _evaluate(task, '```sql\n' + query + '\n```')[0] == 0
    assert _run_sql('SELECT 2 UNION ALL SELECT 1', '', [(1,), (2,)])["passed"] is True
    assert _run_sql('SELECT 2 UNION ALL SELECT 1', '', [(1,), (2,)], ordered=True)["passed"] is False

