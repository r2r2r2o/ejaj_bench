"""test_1567_sql_flush_is_rolled_back — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import sqlite3

def test_sql_flush_is_rolled_back():
 conn=sqlite3.connect(':memory:');conn.execute('create table t (n integer)');conn.commit()
 conn.execute('begin');conn.execute('insert into t values (1)');assert conn.execute('select count(*) from t').fetchone()==(1,)
 conn.rollback();assert conn.execute('select count(*) from t').fetchone()==(0,)

