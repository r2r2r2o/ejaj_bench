"""test_1324_sqlite_demonstrates_filtered_sum_ratio_vs_company_share — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_sqlite_demonstrates_filtered_sum_ratio_vs_company_share():
    import sqlite3
    db=sqlite3.connect(':memory:')
    db.execute('create table sales(region text, amount real)')
    db.executemany('insert into sales values (?,?)',[('PL',100),('US',300)])
    wrong=db.execute("select 100.0*sum(amount)/sum(amount) from sales where region='PL'").fetchone()[0]
    correct=db.execute("with t as (select region,amount,sum(amount) over () total from sales) select 100.0*sum(amount)/max(total) from t where region='PL'").fetchone()[0]
    assert wrong==100 and correct==25

