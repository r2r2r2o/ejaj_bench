"""test_2293_f0196_postgres_results_include_column_names_and_type_oids — wyodrębnione z tests/test_audit_postgres_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import subprocess
import pytest
import shutil
from pathlib import Path
from fixture_paths import FIXTURES
import tempfile
import os
import json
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


def source_sql(finding,case):
    cases=json.loads((FIXTURES/'f0194_f0196_original_answers.json').read_text())
    answer=next(row['answer'] for row in cases if row['finding']==finding and row['label']==case)
    assert answer.startswith('```sql\n') and answer.endswith('\n```')
    return answer[len('```sql\n'):-len('\n```')]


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

