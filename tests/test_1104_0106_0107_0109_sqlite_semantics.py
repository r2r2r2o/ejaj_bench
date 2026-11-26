"""test_1104_0106_0107_0109_sqlite_semantics — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0106_0107_0109_sqlite_semantics():
    import sqlite3
    afin = get_task('sqlite-afinacja')
    assert 'monotoniczny identyfikator' not in afin.expect
    con = sqlite3.connect(':memory:')
    con.execute('create table t(id integer primary key)')
    for _ in range(3): con.execute('insert into t default values')
    con.execute('delete from t where id >= 2')
    assert con.execute('insert into t default values').lastrowid == 2
    persistence = get_task('sqlite-pulapka-persystencja')
    assert 'nie jest trwałość' in persistence.solution
    assert _evaluate(persistence, persistence.solution)[0] == 1
    plan = get_task('sqlite-u-indeks-a-kolacja')
    assert 'SCAN USING COVERING INDEX' in plan.solution
    assert _evaluate(plan, plan.solution)[0] == 1

