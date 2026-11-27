"""test_1233_0195_series_executed_not_just_comments_or_dead_cte — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
pytestmark = [pytest.mark.toolchain]

def test_0195_series_executed_not_just_comments_or_dead_cte():
    task = get_task('pg-generate-series')
    def grade(sql):
        return _evaluate(task, '```sql\n' + sql + '\n```')[0]
    values = 'SELECT n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) ORDER BY n'
    assert grade(task.solution) == 1
    assert grade('SELECT generate_series(2,10,2) AS n') == 1
    assert grade('WITH s AS (SELECT generate_series(1,10) n) SELECT n FROM s WHERE n%2=0 ORDER BY n') == 1
    assert grade(values) == 0
    assert grade(values + ' -- generate_series(1, 10)') == 0
    assert grade('WITH unused AS (SELECT generate_series(1,10) n) ' + values) == 0
    assert grade('SELECT n FROM generate_series(1,9) n WHERE n%2=0 ORDER BY n') == 0

