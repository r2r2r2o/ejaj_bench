"""test_2295_f0171_quoted_identifiers_select_distinct_table_and_column — wyodrębnione z tests/test_audit_postgres_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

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

