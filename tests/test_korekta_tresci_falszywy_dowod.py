"""Usunięcie niewykonalnego żądania numeru kroku z nienumerowanego dowodu."""
import hashlib
import json
from pathlib import Path

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.v3.spec import TaskSpec


def test_dowod_nie_zada_numeru_nienumerowanych_krokow():
    t = get_task('adv-u-dowod-1-rownasie-2')
    assert hashlib.sha256(t.prompt.encode()).hexdigest() != '57aaeb6b2be376f0ab42c4762bac0352d83e8591747adbdf116c6c715fe9a398'
    assert 'wskaż krok' in t.prompt.lower() and 'podaj numer' not in t.prompt.lower()
    assert 'dzielenia przez (a−b)' in t.solution and t.level == 6
    assert _evaluate(t, t.solution, cs_compile=False)[0] == 1.0


def test_ewaluator_zachowuje_wyniki_wybranych_odpowiedzi():
    t = get_task('adv-u-dowod-1-rownasie-2')
    responses = [('', 0.0),
        ('Błąd jest w kroku dzielenia przez (a−b), bo skoro a = b, to a−b = 0. Dzielenie przez zero jest niedozwolone.', 1.0),
        ('Błąd jest w przejściu po podzieleniu przez a−b, bo a−b=0.', 1.0),
        ('Dowód jest poprawny, bo 1=2.', 0.0),
        ('Błąd jest w dzieleniu przez 0.', 1.0)]
    assert [(x, _evaluate(t, x, cs_compile=False)[0]) for x, _ in responses] == responses


def test_publiczny_spec_po_zmianie_pytania_zgodny_z_manifestem():
    m = json.loads((Path(__file__).resolve().parents[1] / 'manifest/task-spec-v3.json').read_text())
    k = 'adv-u-dowod-1-rownasie-2'
    saved = m['tasks'][k]
    actual = TaskSpec.from_task(get_task(k), source_path=saved['source_path']).to_public_dict()
    assert actual == saved  # nie waliduje pełnej ochrony przed wyciekami
