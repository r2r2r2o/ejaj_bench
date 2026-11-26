"""test_2291_f0172_deadlock_aborts_one_transaction_and_retry_can_commit — wyodrębnione z tests/test_audit_postgres_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from concurrent.futures import ThreadPoolExecutor
import threading
import subprocess
import pytest
import shutil
from pathlib import Path
import tempfile
import os
import glob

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

