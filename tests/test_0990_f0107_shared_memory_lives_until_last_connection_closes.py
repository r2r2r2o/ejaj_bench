"""test_0990_f0107_shared_memory_lives_until_last_connection_closes — wyodrębnione z tests/test_main_reference_runtime_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import sqlite3

def test_f0107_shared_memory_lives_until_last_connection_closes():
    uri='file:f0107_reference_test?mode=memory&cache=shared'
    a=sqlite3.connect(uri,uri=True);b=sqlite3.connect(uri,uri=True)
    try:
        a.execute('create table x (v integer)');a.execute('insert into x values (7)');a.commit()
        assert b.execute('select v from x').fetchall()==[(7,)]
        a.close();assert b.execute('select v from x').fetchall()==[(7,)]
    finally:
        a.close();b.close()
    with sqlite3.connect(uri,uri=True) as c:
        assert c.execute("select name from sqlite_master where name='x'").fetchall()==[]
    assert 'nie jest trwała' in get_task('sqlite-pulapka-persystencja').expect

