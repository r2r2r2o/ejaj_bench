"""test_2285_f0173_existing_row_locks_do_not_block_insert — wyodrębnione z tests/test_audit_postgres_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import subprocess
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

