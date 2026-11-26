"""test_2296_f0171_explicit_public_permissive_policy_and_restrictive_difference — wyodrębnione z tests/test_audit_postgres_runtime.py (podział P5: jeden test = jeden plik).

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

