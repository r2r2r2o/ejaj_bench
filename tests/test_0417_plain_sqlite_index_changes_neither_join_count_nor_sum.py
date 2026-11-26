"""test_0417_plain_sqlite_index_changes_neither_join_count_nor_sum — wyodrębnione z tests/test_audit_replay_0029_0062.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import sqlite3

def test_plain_sqlite_index_changes_neither_join_count_nor_sum():
    with sqlite3.connect(':memory:') as c:
        c.executescript('create table a(id integer); create table b(a_id integer,value integer); insert into a values(1),(2); insert into b values(1,7),(1,5),(2,9);')
        query='select count(*),sum(value) from a join b on a.id=b.a_id'
        before=c.execute(query).fetchone()
        c.execute('create index bi on b(a_id)');indexed=c.execute(query).fetchone()
        c.execute('drop index bi');after=c.execute(query).fetchone()
    assert before==indexed==after==(3,21)
    assert 'nie powinien zmieniać' in get_task('debug-u-dwa-objawy-jedna-przyczyna').solution

