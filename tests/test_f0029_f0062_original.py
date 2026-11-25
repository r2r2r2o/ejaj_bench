import json
from pathlib import Path
import sqlite3
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

CASES=json.loads((Path(__file__).parent/'f0029_f0062_original.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_original(case):
    task=get_task(case['key']);bad=case['label']=='swapped-or-xor'
    assert (_evaluate(task,case['answer'])[0]>=2/3) != bad
    assert _evaluate(task,task.solution)[0]==1
    assert _evaluate(task,task.prompt)[0]<2/3

def test_config_rolls_back_without_third_version():
    before=['v1','v2','v2'];after=['v1','v1','v2']
    assert set(before)==set(after)=={'v1','v2'}
    assert 'nie tworzy trzeciej wersji' in get_task('bledy-u-konfiguracja-na-dwoch-maszynach').solution

def test_plain_sqlite_index_changes_neither_join_count_nor_sum():
    with sqlite3.connect(':memory:') as c:
        c.executescript('create table a(id integer); create table b(a_id integer,value integer); insert into a values(1),(2); insert into b values(1,7),(1,5),(2,9);')
        query='select count(*),sum(value) from a join b on a.id=b.a_id'
        before=c.execute(query).fetchone()
        c.execute('create index bi on b(a_id)');indexed=c.execute(query).fetchone()
        c.execute('drop index bi');after=c.execute(query).fetchone()
    assert before==indexed==after==(3,21)
    assert 'nie powinien zmieniać' in get_task('debug-u-dwa-objawy-jedna-przyczyna').solution

def test_bitwise_operators_bound_to_labels():
    x=0b1011;y=0b0110
    assert (x&y,x|y,x^y,x<<1)==(2,15,13,22)
