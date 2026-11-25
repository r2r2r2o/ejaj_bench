"""Lokalny PostgreSQL: ograniczeni świadkowie ustaleń F0173 i F0197.

Uruchamia tymczasowy klaster z zaufanymi SQL na prywatnym sockecie; to nie
jest test sandboxa użytkownika ani dowód dla wszystkich wersji/planów PG.
Wymaga serwera PostgreSQL i opcjonalnej biblioteki psycopg 3; gdy brak,
pytest oznacza moduł jako skipped. Żadna sieć TCP nie jest otwierana.
"""
import glob
from concurrent.futures import ThreadPoolExecutor
import threading
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import pytest

psycopg = pytest.importorskip('psycopg', reason='opcjonalny sterownik psycopg 3')


def find_bindir():
    pg_config=shutil.which('pg_config')
    candidates=[]
    if pg_config:
        out=subprocess.run([pg_config,'--bindir'],text=True,capture_output=True,timeout=10)
        if out.returncode==0: candidates.append(out.stdout.strip())
    candidates.extend(sorted(glob.glob('/usr/lib/postgresql/*/bin'),reverse=True))
    return next((Path(p) for p in candidates if all((Path(p)/x).is_file() for x in ('postgres','initdb','pg_ctl'))),None)


@pytest.fixture(scope='module')
def database():
    bindir=find_bindir()
    if not bindir or os.geteuid()==0:
        pytest.skip('brak serwera PostgreSQL albo initdb uruchomiono jako root')
    # Krótka ścieżka UNIX socketu nie przekracza ograniczenia sockaddr_un.
    root=Path(tempfile.mkdtemp(prefix='f0173-pg-'))
    data=root/'data'; sock=root/'sock'; sock.mkdir()
    init=subprocess.run([str(bindir/'initdb'),'-D',str(data),'-A','trust','--no-locale','--encoding=UTF8'],text=True,capture_output=True,timeout=90)
    if init.returncode:
        shutil.rmtree(root,ignore_errors=True)
        pytest.fail('initdb: '+init.stderr)
    port='55429'
    opts=f"-k {sock} -p {port} -c listen_addresses='' -c fsync=off -c autovacuum_naptime=1s"
    started=subprocess.run([str(bindir/'pg_ctl'),'-D',str(data),'-l',str(root/'server.log'),'-o',opts,'-w','start'],text=True,capture_output=True,timeout=90)
    if started.returncode:
        log=(root/'server.log').read_text(errors='replace') if (root/'server.log').exists() else started.stderr
        shutil.rmtree(root,ignore_errors=True)
        pytest.fail('pg_ctl: '+log)
    try:
        yield {'host':str(sock),'port':port,'dbname':'postgres','user':os.environ.get('USER','user')}
    finally:
        subprocess.run([str(bindir/'pg_ctl'),'-D',str(data),'-m','immediate','-w','stop'],capture_output=True,text=True,timeout=90)
        shutil.rmtree(root,ignore_errors=True)


def connect(database):
    return psycopg.connect(**database,autocommit=True,connect_timeout=5)


@pytest.mark.parametrize('isolation,after_insert', [('READ COMMITTED',175),('REPEATABLE READ',150)])
def test_f0173_existing_row_locks_do_not_block_insert(database,isolation,after_insert):
    with connect(database) as setup:
        setup.execute('DROP TABLE IF EXISTS f0173_totals')
        setup.execute('CREATE TABLE f0173_totals(id int primary key, amount int not null)')
        setup.execute('INSERT INTO f0173_totals VALUES (1,100),(2,50)')
    with connect(database) as reader, connect(database) as writer:
        reader.execute(f'BEGIN ISOLATION LEVEL {isolation}')
        assert reader.execute('SELECT sum(amount) FROM f0173_totals').fetchone()[0]==150
        assert reader.execute('SELECT id FROM f0173_totals ORDER BY id FOR SHARE').fetchall()==[(1,),(2,)]
        writer.execute("SET statement_timeout='2s'")
        writer.execute('INSERT INTO f0173_totals VALUES (3,25)')
        assert reader.execute('SELECT sum(amount) FROM f0173_totals').fetchone()[0]==after_insert
        reader.execute('COMMIT')
        assert reader.execute('SELECT sum(amount) FROM f0173_totals').fetchone()[0]==175


def test_f0173_table_share_lock_blocks_inserts_until_commit(database):
    with connect(database) as setup:
        setup.execute('DROP TABLE IF EXISTS f0173_tablelock')
        setup.execute('CREATE TABLE f0173_tablelock(id int primary key)')
        setup.execute('INSERT INTO f0173_tablelock VALUES (1)')
    with connect(database) as reader, connect(database) as writer:
        reader.execute('BEGIN')
        reader.execute('LOCK TABLE f0173_tablelock IN SHARE MODE')
        assert reader.execute('SELECT count(*) FROM f0173_tablelock').fetchone()[0]==1
        writer.execute("SET statement_timeout='300ms'")
        with pytest.raises(psycopg.errors.QueryCanceled):
            writer.execute('INSERT INTO f0173_tablelock VALUES (2)')
        assert reader.execute('SELECT count(*) FROM f0173_tablelock').fetchone()[0]==1
        reader.execute('COMMIT')
        writer.execute('INSERT INTO f0173_tablelock VALUES (2)')
        assert reader.execute('SELECT count(*) FROM f0173_tablelock').fetchone()[0]==2


def explain(connection,query,params=()):
    return connection.execute('EXPLAIN (FORMAT JSON, COSTS OFF) '+query,params).fetchone()[0][0]['Plan']


def nodes(plan):
    yield plan
    for child in plan.get('Plans',[]):
        yield from nodes(child)


def test_f0197_varchar_text_binary_compatible_index_condition(database):
    with connect(database) as c:
        c.execute('DROP TABLE IF EXISTS f0197_codes')
        c.execute('CREATE TABLE f0197_codes(v varchar NOT NULL)')
        c.execute('INSERT INTO f0197_codes SELECT g::text FROM generate_series(1,50000) AS g')
        c.execute('CREATE INDEX f0197_codes_v ON f0197_codes(v)')
        c.execute('ANALYZE f0197_codes')
        c.execute('SET enable_seqscan=off')
        for query in ('SELECT * FROM f0197_codes WHERE v = %s::text',
                      'SELECT * FROM f0197_codes WHERE v::text = %s::text'):
            plan=explain(c,query,('4242',))
            assert any(n.get('Index Cond') for n in nodes(plan)),json.dumps(plan)
            assert c.execute(query,('4242',)).fetchall()==[('4242',)]
        # Ograniczony kontrast: konwersja varchar->bigint nie jest tym samym
        # co binarnie zgodne varchar->text. Nawet Index Only Scan może czytać
        # cały indeks i filtrować; pytamy o Index Cond, nie tylko nazwę węzła.
        plan=explain(c,'SELECT * FROM f0197_codes WHERE v::bigint = %s',(4242,))
        assert not any(n.get('Index Cond') for n in nodes(plan)),json.dumps(plan)
        assert c.execute('SELECT * FROM f0197_codes WHERE v::bigint = %s',(4242,)).fetchall()==[('4242',)]


def test_f0174_pg17_nonleading_composite_btree_is_eligible(database):
    with connect(database) as c:
        c.execute('DROP TABLE IF EXISTS f0174_events')
        c.execute('CREATE TABLE f0174_events(status int, created date)')
        c.execute("INSERT INTO f0174_events SELECT g%5, DATE '2020-01-01'+(g%3650) FROM generate_series(1,100000) g")
        c.execute('CREATE INDEX f0174_status_created ON f0174_events(status,created)')
        c.execute('ANALYZE f0174_events')
        c.execute('SET enable_seqscan=off')
        query="SELECT * FROM f0174_events WHERE created >= DATE '2029-12-01' AND created < DATE '2030-01-01'"
        plan=explain(c,query)
        # Eligibility under forced planner preference, not a speed claim.
        assert any(n.get('Index Name')=='f0174_status_created' and 'created' in n.get('Index Cond','')
                   for n in nodes(plan)),json.dumps(plan)
        count=c.execute('SELECT count(*) FROM ('+query+') q').fetchone()[0]
        assert count>0


@pytest.mark.skipif(os.environ.get('RUN_PG_AUTOVACUUM_TESTS')!='1', reason='opcja wolna, wymaga autovacuum w lokalnym klastrze')
def test_f0175_ordinary_autovacuum_yields_to_access_exclusive(database):
    """Realny worker i żądanie blokady, nie symulacja ręcznym VACUUM."""
    with connect(database) as c:
        c.execute('DROP TABLE IF EXISTS f0175_vacuum')
        c.execute('CREATE TABLE f0175_vacuum (id int, payload text) WITH '
                  '(autovacuum_vacuum_threshold=5, autovacuum_vacuum_scale_factor=0, '
                  'autovacuum_vacuum_insert_threshold=-1, autovacuum_analyze_threshold=100000000, '
                  'autovacuum_vacuum_cost_delay=20, autovacuum_vacuum_cost_limit=2)')
        c.execute("INSERT INTO f0175_vacuum SELECT g, repeat('x',500) FROM generate_series(1,50000) g")
        c.execute('DELETE FROM f0175_vacuum WHERE id%2=0')
        deadline=time.monotonic()+40
        worker=None
        while time.monotonic()<deadline:
            row=c.execute("SELECT pid FROM pg_stat_activity WHERE query LIKE 'autovacuum: VACUUM %f0175_vacuum%' AND query NOT LIKE '%wraparound%' AND pid<>pg_backend_pid() LIMIT 1").fetchone()
            if row:
                worker=row[0];break
            time.sleep(.1)
        assert worker is not None, 'ordinary autovacuum worker did not appear within 40 s'
        c.execute("SET statement_timeout='5s'")
        c.execute('BEGIN')
        try:
            c.execute('LOCK TABLE f0175_vacuum IN ACCESS EXCLUSIVE MODE')
            # Potwierdź, że zidentyfikowany zwykły worker nie trzyma już
            # konfliktującego locku. To nie bada anti-wraparound.
            held=c.execute("SELECT count(*) FROM pg_locks WHERE pid=%s AND relation='f0175_vacuum'::regclass AND granted",(worker,)).fetchone()[0]
            assert held==0
        finally:
            c.execute('ROLLBACK')


def test_f0171_rls_default_deny_weak_policy_and_ownership(database):
    with connect(database) as c:
        for role in ('f0171_alice','f0171_bob','f0171_owner'):
            c.execute('CREATE ROLE '+role+' NOLOGIN')
        c.execute('CREATE TABLE f0171_documents(id int, wlasciciel text, tresc text)')
        c.execute("INSERT INTO f0171_documents VALUES (1,'f0171_alice','a'),(2,'f0171_bob','b')")
        c.execute('ALTER TABLE f0171_documents OWNER TO f0171_owner')
        c.execute('GRANT SELECT ON f0171_documents TO f0171_alice, f0171_bob')
        c.execute('ALTER TABLE f0171_documents ENABLE ROW LEVEL SECURITY')
        c.execute('SET ROLE f0171_alice')
        assert c.execute('SELECT id FROM f0171_documents').fetchall()==[]
        c.execute('RESET ROLE')
        c.execute('CREATE POLICY weak ON f0171_documents FOR SELECT USING (current_user IS NOT NULL)')
        c.execute('SET ROLE f0171_alice')
        assert c.execute('SELECT id FROM f0171_documents ORDER BY id').fetchall()==[(1,),(2,)]
        c.execute('RESET ROLE')
        c.execute('DROP POLICY weak ON f0171_documents')
        c.execute('CREATE POLICY own ON f0171_documents FOR SELECT USING (wlasciciel=current_user)')
        c.execute('SET ROLE f0171_alice')
        assert c.execute('SELECT id FROM f0171_documents').fetchall()==[(1,)]
        c.execute('SET ROLE f0171_bob')
        assert c.execute('SELECT id FROM f0171_documents').fetchall()==[(2,)]
        c.execute('SET ROLE f0171_owner')
        assert c.execute('SELECT id FROM f0171_documents ORDER BY id').fetchall()==[(1,),(2,)]
        c.execute('RESET ROLE')
        # Policies are permissive by default: a second broad SELECT policy is
        # OR-combined, so the exact owner policy alone no longer guarantees RLS.
        c.execute('CREATE POLICY broad ON f0171_documents FOR SELECT USING (true)')
        c.execute('SET ROLE f0171_alice')
        assert c.execute('SELECT id FROM f0171_documents ORDER BY id').fetchall()==[(1,),(2,)]
        c.execute('RESET ROLE')
        c.execute('DROP POLICY broad ON f0171_documents')
        c.execute('ALTER POLICY own ON f0171_documents USING (true)')
        c.execute('SET ROLE f0171_alice')
        assert c.execute('SELECT id FROM f0171_documents ORDER BY id').fetchall()==[(1,),(2,)]
        c.execute('RESET ROLE')
        c.execute('ALTER POLICY own ON f0171_documents USING (wlasciciel=current_user)')
        c.execute('ALTER TABLE f0171_documents DISABLE ROW LEVEL SECURITY')
        c.execute('SET ROLE f0171_alice')
        assert c.execute('SELECT id FROM f0171_documents ORDER BY id').fetchall()==[(1,),(2,)]
        c.execute('RESET ROLE')


def test_f0172_deadlock_aborts_one_transaction_and_retry_can_commit(database):
    with connect(database) as c:
        c.execute('CREATE TABLE f0172_accounts(id int primary key, v int)')
        c.execute('INSERT INTO f0172_accounts VALUES (1,10),(2,20)')
    barrier=threading.Barrier(2,timeout=5)
    def transaction(first,second):
        with connect(database) as c:
            c.execute("SET deadlock_timeout='100ms'")
            c.execute("SET lock_timeout='5s'")
            c.execute('BEGIN')
            try:
                c.execute('UPDATE f0172_accounts SET v=v+1 WHERE id=%s',(first,))
                barrier.wait()
                c.execute('UPDATE f0172_accounts SET v=v+1 WHERE id=%s',(second,))
                c.execute('COMMIT')
                return 'committed'
            except psycopg.errors.DeadlockDetected as exc:
                assert exc.sqlstate=='40P01'
                c.execute('ROLLBACK')
                return 'deadlock-victim'
    with ThreadPoolExecutor(max_workers=2) as executor:
        a=executor.submit(transaction,1,2)
        b=executor.submit(transaction,2,1)
        results=[a.result(timeout=10),b.result(timeout=10)]
    assert sorted(results)==['committed','deadlock-victim']
    with connect(database) as c:
        assert c.execute('SELECT v FROM f0172_accounts ORDER BY id').fetchall()==[(11,),(21,)]
        # The victim's entire transaction is retried, not merely the failed
        # second statement. Consistent order is an application protocol.
        c.execute('BEGIN')
        for ident in (1,2):
            c.execute('UPDATE f0172_accounts SET v=v+1 WHERE id=%s',(ident,))
        c.execute('COMMIT')
        assert c.execute('SELECT v FROM f0172_accounts ORDER BY id').fetchall()==[(12,),(22,)]


def source_sql(finding,case):
    cases=json.loads((Path(__file__).parent/'f0194_f0196_original_answers.json').read_text())
    answer=next(row['answer'] for row in cases if row['finding']==finding and row['label']==case)
    assert answer.startswith('```sql\n') and answer.endswith('\n```')
    return answer[len('```sql\n'):-len('\n```')]


def test_f0194_original_vs_reference_with_duplicate_names(database):
    from decimal import Decimal
    from localbench.tasks.native_ext_tasks import SKLEP_SETUP
    from localbench.tasks import get_task
    historical=source_sql('F0194','pending_original_sql_reference')
    active=get_task('pg-agregacja-having').solution
    # Confirm the exact historical answer differs from the current reference.
    assert 'GROUP BY k.imie' in historical
    with connect(database) as c:
        c.execute(SKLEP_SETUP,prepare=False)
        baseline=[('Bob',Decimal('450')),('Ala',Decimal('350'))]
        assert c.execute(historical).fetchall()==baseline
        assert c.execute(active).fetchall()==baseline
        c.execute("INSERT INTO klienci VALUES (4,'Ala','Lodz')")
        c.execute("INSERT INTO zamowienia VALUES (14,4,300,'2026-04-01')")
        assert c.execute(historical).fetchall()==[('Ala',Decimal('650')),('Bob',Decimal('450'))]
        assert c.execute(active).fetchall()==[('Bob',Decimal('450')),('Ala',Decimal('350')),('Ala',Decimal('300'))]


def test_f0196_postgres_results_include_column_names_and_type_oids(database):
    from localbench.tasks import get_task
    with connect(database) as c:
        task=get_task('pg-typ-jsonb')
        c.execute(task.sql_setup,prepare=False)
        good=c.execute(task.solution)
        assert [(col.name,col.type_code) for col in good.description]==[('typ',25),('czas',23)]
        assert good.fetchall()==[('login',12)]
        bad=c.execute(source_sql('F0196','text_type_and_wrong_column_aliases'))
        assert [(col.name,col.type_code) for col in bad.description]==[('wrong_typ',25),('wrong_czas',25)]
        assert bad.fetchall()==[('login','12')]


def test_f0195_equal_rows_do_not_prove_required_series_was_used(database):
    from localbench.tasks import get_task
    with connect(database) as c:
        good=c.execute(get_task('pg-generate-series').solution).fetchall()
        wrong=c.execute(source_sql('F0195','no_required_generate_series')).fetchall()
        assert good==wrong==[(2,),(4,),(6,),(8,),(10,)]


def test_f0171_quoted_identifiers_select_distinct_table_and_column(database):
    """Świadek rozróżnienia: cudzysłowy zachowują wielkość liter w PG."""
    with connect(database) as c:
        c.execute('CREATE ROLE f0171_case_alice NOLOGIN')
        c.execute('CREATE TABLE dokumenty(id int, wlasciciel text, "WLASCICIEL" text)')
        c.execute('CREATE TABLE "DOKUMENTY"(id int, wlasciciel text)')
        c.execute("INSERT INTO dokumenty VALUES (1,'f0171_case_alice','other'),(2,'other','f0171_case_alice')")
        c.execute('GRANT SELECT ON dokumenty TO f0171_case_alice')
        c.execute('ALTER TABLE "DOKUMENTY" ENABLE ROW LEVEL SECURITY')
        state=c.execute("SELECT relname,relrowsecurity FROM pg_class WHERE relname IN ('dokumenty','DOKUMENTY') ORDER BY relname").fetchall()
        assert state==[('DOKUMENTY',True),('dokumenty',False)]
        c.execute('ALTER TABLE DOKUMENTY ENABLE ROW LEVEL SECURITY')
        c.execute('CREATE POLICY own ON dokumenty FOR SELECT USING ("WLASCICIEL"=current_user)')
        c.execute('SET ROLE f0171_case_alice')
        assert c.execute('SELECT id FROM dokumenty').fetchall()==[(2,)]
        c.execute('RESET ROLE')
        c.execute('ALTER POLICY own ON dokumenty USING (wlasciciel=current_user)')
        c.execute('SET ROLE f0171_case_alice')
        assert c.execute('SELECT id FROM dokumenty').fetchall()==[(1,)]
        c.execute('RESET ROLE')


def test_f0171_explicit_public_permissive_policy_and_restrictive_difference(database):
    with connect(database) as c:
        c.execute('CREATE ROLE f0171_public_alice NOLOGIN')
        c.execute('CREATE ROLE f0171_public_bob NOLOGIN')
        c.execute('CREATE TABLE f0171_public_docs(id int, wlasciciel text)')
        c.execute("INSERT INTO f0171_public_docs VALUES (1,'f0171_public_alice'),(2,'f0171_public_bob')")
        c.execute('GRANT SELECT ON f0171_public_docs TO f0171_public_alice, f0171_public_bob')
        c.execute('ALTER TABLE f0171_public_docs ENABLE ROW LEVEL SECURITY')
        c.execute('CREATE POLICY own ON f0171_public_docs AS PERMISSIVE FOR SELECT TO PUBLIC USING (wlasciciel=current_user)')
        for role,row in [('f0171_public_alice',1),('f0171_public_bob',2)]:
            c.execute('SET ROLE '+role)
            assert c.execute('SELECT id FROM f0171_public_docs').fetchall()==[(row,)]
            c.execute('RESET ROLE')
        c.execute('DROP POLICY own ON f0171_public_docs')
        c.execute('CREATE POLICY own ON f0171_public_docs AS RESTRICTIVE FOR SELECT TO PUBLIC USING (wlasciciel=current_user)')
        c.execute('SET ROLE f0171_public_alice')
        assert c.execute('SELECT id FROM f0171_public_docs').fetchall()==[]
        c.execute('RESET ROLE')
