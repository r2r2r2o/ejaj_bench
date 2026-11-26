"""test_1284_sqlite_null_window_history_and_time_grain — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_sqlite_null_window_history_and_time_grain():
    import sqlite3
    c=sqlite3.connect(':memory:')
    c.executescript('''
    CREATE TABLE sales(region TEXT, amount INT);
    INSERT INTO sales VALUES (NULL,7),('A',3);
    CREATE TABLE balances(d TEXT, v INT);
    INSERT INTO balances VALUES ('2026-01-01',1),('2026-01-02',1),('2026-02-01',10);
    CREATE TABLE dim(sk INT, region TEXT); INSERT INTO dim VALUES (1,'old'),(2,'new');
    CREATE TABLE facts(dim_sk INT, amount INT); INSERT INTO facts VALUES(1,7);
    ''')
    assert c.execute('SELECT SUM(amount) FROM sales').fetchone()[0]==10
    assert sum(x[0] for x in c.execute('SELECT SUM(amount) FROM sales GROUP BY region'))==10
    naive=c.execute("SELECT SUM(amount)*1.0 / SUM(SUM(amount)) OVER () FROM sales WHERE region='A' GROUP BY region").fetchone()[0]
    correct=c.execute("WITH totals AS (SELECT region,SUM(amount) AS v FROM sales GROUP BY region), t AS (SELECT region,v,SUM(v) OVER() AS total FROM totals) SELECT v*1.0/total FROM t WHERE region='A'").fetchone()[0]
    assert naive==1 and correct==0.3
    daily=c.execute('SELECT AVG(v) FROM balances').fetchone()[0]
    monthly=c.execute("SELECT AVG(v) FROM balances WHERE d IN (SELECT MAX(d) FROM balances GROUP BY substr(d,1,7))").fetchone()[0]
    assert daily==4 and monthly==5.5
    assert c.execute('SELECT dim.region FROM facts JOIN dim ON facts.dim_sk=dim.sk').fetchone()[0]=='old'

