"""Dookreślony schemat i identyfikacja klientów w zadaniu PostgreSQL."""
import hashlib
import json
from pathlib import Path

import pytest
from localbench.tasks import get_task
from localbench.v3.spec import TaskSpec


def test_pytanie_podaje_klucz_i_rozroznia_osoby_o_tym_samym_imieniu():
    t = get_task('pg-agregacja-having')
    assert hashlib.sha256(t.prompt.encode()).hexdigest() != 'e86adf5586a9717f9518803143038540dfc08f1f2f6f8fb84d1e527d625fa6f1'
    assert '`klienci(id, imie)`' in t.prompt
    assert '`zamowienia(klient_id, kwota)`' in t.prompt
    assert '`klienci.id`' in t.prompt and '`zamowienia.klient_id`' in t.prompt
    assert 'osobno' in t.prompt and 'imiona mogą się powtarzać' in t.prompt
    assert hashlib.sha256(t.sql_setup.encode()).hexdigest() == 'c14df48bf5281140a3829828ced38c8dbd83ecebda8dc67fb9aaf142680f01ce'
    assert t.sql_expected == [('Bob', 450.0), ('Ala', 350.0), ('Ala', 300.0)]
    assert t.level == 2 and 'GROUP BY k.id, k.imie' in t.solution


def test_publiczny_spec_po_korekcie_zgodny_z_manifestem():
    k = 'pg-agregacja-having'
    manifest = json.loads((Path(__file__).resolve().parents[1] / 'manifest/task-spec-v3.json').read_text())
    saved = manifest['tasks'][k]
    actual = TaskSpec.from_task(get_task(k), source_path=saved['source_path']).to_public_dict()
    assert actual == saved  # sprawdza jeden wpis, nie komplet przecieków


@pytest.mark.toolchain
def test_pglite_grader_weryfikuje_kolejnosc_wierszy():
    """Wykonuje wyłącznie dwa jawne zaufane SELECT-y na fikcyjnym zbiorze."""
    from localbench.quality import _evaluate
    t = get_task('pg-agregacja-having')
    correct = '```sql\n' + t.solution + '\n```'
    backwards = correct.replace('ORDER BY suma DESC', 'ORDER BY suma ASC')
    assert backwards != correct
    assert _evaluate(t, correct, cs_compile=False)[0] == 1.0
    assert _evaluate(t, backwards, cs_compile=False)[0] == 0.0
