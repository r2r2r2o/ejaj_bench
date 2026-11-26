"""test_2287_f0197_varchar_text_binary_compatible_index_condition — wyodrębnione z tests/test_audit_postgres_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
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

