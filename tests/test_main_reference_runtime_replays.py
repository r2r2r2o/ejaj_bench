"""Bezpieczne odtworzenia oryginalnych twierdzeń i aktywnych referencji."""
import copy
from fractions import Fraction
import gc
import sqlite3
import weakref
from localbench.tasks import get_task

def test_f0014_report_function_and_active_prompt():
    def bez_parzystych(xs):
        for x in xs:
            if x % 2 == 0: xs.remove(x)
        return xs
    assert bez_parzystych([2,4,6])==[4]
    assert bez_parzystych([2,4,5])==[4,5]
    t=get_task('prog-h-usuwanie-z-listy-w-petli')
    assert '`[2, 4, 6]` wynik to `[4]`' in t.prompt

def test_f0028_fraction_and_corrected_reference():
    x=Fraction(1,1)/(Fraction(1,6)+Fraction(1,12)+Fraction(1,18))
    assert x==Fraction(36,11)
    assert (x-3)*60==Fraction(180,11)
    assert '≈ 3 h 16 min' in get_task('v-top-zbiornik-trzy-krany').expect

def test_f0031_list_iteration_matches_corrected_reference():
    xs=[-1,-2,3]
    for x in xs:
        if x<0: xs.remove(x)
    assert xs==[-2,3]
    assert 'niezdefiniowany wynik' not in get_task('debug-h-mutacja-listy').solution.lower()

def test_f0032_deepcopy_preserves_alias_and_new_rows_do_not():
    x=copy.deepcopy([[0]*3]*3);x[0][0]=1
    assert x[0] is x[1] and x==[[1,0,0]]*3
    y=[[0]*3 for _ in range(3)];y[0][0]=1
    assert y[0] is not y[1] and y[1][0]==0
    assert 'Deepcopy całej' in get_task('debug-v-referencja-wspoldzielona').solution

def test_f0082_unrooted_cycles_can_be_collected():
    class Node: pass
    a=Node();b=Node();a.other=b;b.other=a
    wa,wb=weakref.ref(a),weakref.ref(b)
    del a,b;gc.collect()
    assert wa() is None and wb() is None
    assert 'nieosiągalny cykl' in get_task('wzorce-v-obserwator-ktory-nie-odsubskrybowuje').solution

def test_f0106_sqlite_reuses_deleted_highest_rowid():
    with sqlite3.connect(':memory:') as c:
        c.execute('create table t (id integer primary key)')
        for _ in range(3): c.execute('insert into t default values')
        c.execute('delete from t where id>=2')
        assert c.execute('insert into t default values').lastrowid==2
    assert 'ponownie użyte' in get_task('sqlite-afinacja').expect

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

def test_f0109_full_index_scan_is_not_no_index():
    with sqlite3.connect(':memory:') as c:
        c.executescript('create table t (a text); create index ia on t(a); insert into t values (\'a\'),(\'ba\');')
        plan=' '.join(str(r[-1]) for r in c.execute("explain query plan select a from t where a like '%a%' order by a"))
    assert 'SCAN' in plan and 'USING COVERING INDEX' in plan
    assert 'SCAN USING COVERING INDEX' in get_task('sqlite-u-indeks-a-kolacja').solution

def test_f0059_missionaries_crossing_shortest_path():
    from collections import deque
    start=(3,3,1);goal=(0,0,0)
    def safe(m,c): return (m==0 or m>=c) and (3-m==0 or 3-m>=3-c)
    q=deque([(start,0)]); seen={start};distance=None
    while q:
        (m,c,boat),d=q.popleft()
        if (m,c,boat)==goal:
            distance=d;break
        for dm in range(3):
            for dc in range(3):
                if not 1<=dm+dc<=2:continue
                factor=-1 if boat else 1
                nm,nc=m+factor*dm,c+factor*dc
                nxt=(nm,nc,1-boat)
                if 0<=nm<=3 and 0<=nc<=3 and safe(nm,nc) and nxt not in seen:
                    seen.add(nxt);q.append((nxt,d+1))
    assert distance==11
    task=get_task('log-planowanie-wiezienie')
    assert 'na którym są misjonarze' in task.prompt
    assert '6 w stronę docelową + 5 powrotów' in task.solution
