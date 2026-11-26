"""test_0989_f0106_sqlite_reuses_deleted_highest_rowid — wyodrębnione z tests/test_main_reference_runtime_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import sqlite3

def test_f0106_sqlite_reuses_deleted_highest_rowid():
    with sqlite3.connect(':memory:') as c:
        c.execute('create table t (id integer primary key)')
        for _ in range(3): c.execute('insert into t default values')
        c.execute('delete from t where id>=2')
        assert c.execute('insert into t default values').lastrowid==2
    assert 'ponownie użyte' in get_task('sqlite-afinacja').expect

