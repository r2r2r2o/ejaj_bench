"""test_1402_sqlite_group_by_null_keeps_measure_values — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_sqlite_group_by_null_keeps_measure_values():
    import sqlite3
    db=sqlite3.connect(':memory:')
    db.execute('create table facts(region text, amount integer)')
    db.executemany('insert into facts values (?,?)', [(None,2),(None,3),('PL',7)])
    rows=db.execute('select region, sum(amount), count(*) from facts group by region').fetchall()
    assert (None,5,2) in rows and sum(row[1] for row in rows)==12
    assert db.execute('select count(region),count(*) from facts').fetchone()==(1,3)

