"""Historyczne wzorce i poprawne odpowiedzi; bez kwalifikacji prawnej faktury."""
import json
import sqlite3
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0111_f0138_original.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_original_and_corrected(case):
    t=get_task(case['key'])
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,case['old_solution'])[0]<2/3
    if case['finding'] in ('F0111','F0113','F0124','F0131'):
        assert _evaluate(t,case['answer'])[0]>=2/3

def test_replay_same_positive_insert_changes_sum():
    db=sqlite3.connect(':memory:');db.execute('create table t (amount integer)')
    db.execute('insert into t values (10)'); assert db.execute('select sum(amount) from t').fetchone()[0]==10
    db.execute('insert into t values (10)'); assert db.execute('select sum(amount) from t').fetchone()[0]==20

def test_two_vat_rounding_conventions():
    q=Decimal('.01');rate=Decimal('.23');one=Decimal('.035')
    assert (one*rate).quantize(q,rounding=ROUND_HALF_UP)*100==Decimal('1.00')
    assert (one*100*rate).quantize(q,rounding=ROUND_HALF_UP)==Decimal('.81')


def test_deterministic_cache_keys_do_not_change_values():
    f=lambda x:x*x
    cache={('12:00',7):f(7),('12:01',7):f(7)}
    assert len(cache)==2 and len(set(cache.values()))==1
