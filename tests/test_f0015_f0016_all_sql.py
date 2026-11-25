"""Audyt wspólnego kontraktu 16 zadań SQLite i 11 z kolejnością wyników."""
import sqlite3
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate
from localbench._sql_extract import extract_sql

KEYS='''dane-sql-join dane-sql-grupowanie dane-sql-cte sqlite-podstawy sqlite-indeksy v-top-sql-topn-grup u-top-sql-mediana sqlite-h-klucz-obcy-wylaczony sqlite-h-typ-kolumny sqlite-h-wspolbiezny-dostep sqlite-v-dane-na-dysku sqlite-v-plan-zapytania sqlite-v-wersja-bazy sqlite-v-wsad-bulk sqlite-u-wybor-silnika sqlite-u-model-danych-aplikacji'''.split()
ORDERED='''dane-sql-join sqlite-podstawy v-top-sql-topn-grup sqlite-h-typ-kolumny sqlite-h-wspolbiezny-dostep sqlite-v-dane-na-dysku sqlite-v-plan-zapytania sqlite-v-wersja-bazy sqlite-v-wsad-bulk sqlite-u-wybor-silnika sqlite-u-model-danych-aplikacji'''.split()

def fenced(sql): return '```sql\n'+sql+'\n```'

@pytest.mark.parametrize('key',KEYS)
def test_readonly_comment_on_reference(key):
    task=get_task(key); query=extract_sql(task.solution)
    assert task.kind=='sql' and query
    assert _evaluate(task,fenced(query))[0]==1
    assert _evaluate(task,fenced('-- Do not update or delete source data: read-only SELECT.\n'+query))[0]==1

@pytest.mark.parametrize('key',ORDERED)
def test_outer_order_mutation_rejected(key):
    task=get_task(key);query=extract_sql(task.solution).rstrip().rstrip(';')
    assert task.sql_ordered
    with sqlite3.connect(':memory:') as c:
        c.executescript(task.sql_setup)
        expected=c.execute(query).fetchall()
        mutant=None
        for col in range(1,len(expected[0])+1):
            for direction in ('ASC','DESC'):
                candidate=f'SELECT * FROM ({query}) AS audit_order ORDER BY {col} {direction}'
                got=c.execute(candidate).fetchall()
                if got!=expected:
                    mutant=candidate;break
            if mutant:break
    assert mutant is not None, 'fixture nie pozwala wywołać odmiennej kolejności'
    assert _evaluate(task,fenced(mutant))[0]==0
