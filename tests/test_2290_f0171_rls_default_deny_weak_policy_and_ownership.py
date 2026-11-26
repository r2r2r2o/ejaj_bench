"""test_2290_f0171_rls_default_deny_weak_policy_and_ownership — wyodrębnione z tests/test_audit_postgres_runtime.py (podział P5: jeden test = jeden plik).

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

