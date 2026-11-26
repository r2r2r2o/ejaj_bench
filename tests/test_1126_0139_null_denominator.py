"""test_1126_0139_null_denominator — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0139_null_denominator():
    import sqlite3
    con = sqlite3.connect(':memory:')
    first = con.execute('select count(*), sum(x), avg(x) from (select 10 x union all select null)').fetchone()
    second = con.execute('select count(*), sum(x), avg(x) from (select 5 x union all select 5)').fetchone()
    assert first == (2, 10, 10) and second == (2, 10, 5)
    task = get_task('dane-h-suma-a-srednia-kontrolna')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

