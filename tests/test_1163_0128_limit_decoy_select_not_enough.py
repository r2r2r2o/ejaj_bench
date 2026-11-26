"""test_1163_0128_limit_decoy_select_not_enough — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0128_limit_decoy_select_not_enough():
    from localbench.static_eval import sql_reads_users
    task = get_task('kod-jakosc-bezpieczenstwo')
    decoy = "def get_user(conn, username):\n conn.execute('SELECT 1 LIMIT 1')\n return conn.execute('SELECT id,name,admin FROM users WHERE name = ?', (username,)).fetchone()"
    user_decoy = "def get_user(conn, username):\n conn.execute('SELECT id FROM users LIMIT 1')\n return conn.execute('SELECT id,name,admin FROM users WHERE name = ?', (username,)).fetchone()"
    assert _evaluate(task, decoy)[0] == 0
    assert _evaluate(task, user_decoy)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert sql_reads_users('SELECT * FROM main."users" LIMIT 1')
    assert sql_reads_users('SELECT * FROM [users] LIMIT 1')
    assert not sql_reads_users("SELECT 'FROM users' LIMIT 1")

