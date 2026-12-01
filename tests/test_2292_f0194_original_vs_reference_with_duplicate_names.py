"""test_2292_f0194_original_vs_reference_with_duplicate_names — wyodrębnione z tests/test_audit_postgres_runtime.py (podział P5: jeden test = jeden plik).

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


def test_f0194_original_vs_reference_with_duplicate_names(database):
    from decimal import Decimal
    # SKLEP_SETUP istniał historycznie w localbench.tasks.native.native_ext_tasks;
    # po podziale P3/P5 ta sama stała leży w definicji zadania (1551). Ładujemy ją
    # stamtąd — bez zmiany danych ani logiki testu.
    import importlib.util
    _spec = importlib.util.spec_from_file_location(
        'pg_agregacja_having_task',
        Path(__file__).resolve().parent.parent / 'localbench' / 'tasks' / 'native' / '1551_pg-agregacja-having_E.py')
    _mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    SKLEP_SETUP = _mod.SKLEP_SETUP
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

