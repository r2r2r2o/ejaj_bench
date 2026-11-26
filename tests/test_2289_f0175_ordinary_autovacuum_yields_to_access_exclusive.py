"""test_2289_f0175_ordinary_autovacuum_yields_to_access_exclusive — wyodrębnione z tests/test_audit_postgres_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import os
import pytest
import time
import subprocess
import shutil
from pathlib import Path
import tempfile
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

