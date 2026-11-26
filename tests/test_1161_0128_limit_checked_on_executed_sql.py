"""test_1161_0128_limit_checked_on_executed_sql — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0128_limit_checked_on_executed_sql():
    from localbench.static_eval import sql_has_top_level_limit_one
    task = get_task('kod-jakosc-bezpieczenstwo')
    bad = "def get_user(conn, username):\n return conn.execute('SELECT id,name,admin FROM users WHERE name = ?', (username,)).fetchone()"
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    dynamic = "def get_user(conn, username):\n q = 'SELECT id,name,admin FROM users WHERE name = ? ' + 'LIMIT ' + '1'\n return conn.cursor().execute(q, (username,)).fetchone()"
    assert _evaluate(task, dynamic)[0] == 1
    assert not sql_has_top_level_limit_one("SELECT 'limit 1' -- limit 1\n")
    assert not sql_has_top_level_limit_one('SELECT * FROM (SELECT 1 LIMIT 1)')
    assert not sql_has_top_level_limit_one('SELECT * FROM x LIMIT 1, 10')
    assert not sql_has_top_level_limit_one('SELECT * FROM x LIMIT 1+100')
    assert sql_has_top_level_limit_one('SELECT * FROM x LIMIT 1 OFFSET 2')

