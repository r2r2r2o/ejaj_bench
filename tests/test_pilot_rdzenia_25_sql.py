import pytest

from localbench.quality import _evaluate
from localbench.sandbox import exec_policy
from localbench.tasks import get_task
from localbench.v3.reference import reference_solution

pytestmark = pytest.mark.toolchain

_WINDOW = '''WITH ranked AS (
    SELECT z.klient_id, z.data, z.kwota,
           ROW_NUMBER() OVER (PARTITION BY z.klient_id ORDER BY z.kwota DESC, z.id DESC) AS rn
    FROM zamowienia z
)
SELECT k.imie, r.data, r.kwota FROM ranked r JOIN klienci k ON k.id = r.klient_id WHERE r.rn = 1'''

_ANTI_JOIN = '''SELECT k.imie, z.data, z.kwota
FROM klienci k JOIN zamowienia z ON z.klient_id = k.id
WHERE NOT EXISTS (
    SELECT 1 FROM zamowienia other
    WHERE other.klient_id = z.klient_id
      AND (other.kwota > z.kwota OR (other.kwota = z.kwota AND other.id > z.id))
)
ORDER BY z.id ASC'''


@pytest.fixture(scope='module', autouse=True)
def isolated_worker():
    policy = exec_policy()
    if policy['mode'] != 'isolated' or policy['unsafe_override']:
        pytest.skip('wymaga zweryfikowanej izolacji bez LOCALBENCH_UNSAFE_EXEC')


def _score(query):
    task = get_task('dane-sql-cte')
    assert task is not None
    return _evaluate(task, f'```sql\n{query}\n```')


@pytest.mark.parametrize('query', [_WINDOW, _ANTI_JOIN], ids=['window', 'anti-join'])
def test_sql_max_order_by_client_accepts_equivalent_queries(query):
    score, detail = _score(query)
    assert score == 1.0, detail


@pytest.mark.parametrize('query', [
    pytest.param(_WINDOW.replace(', z.id DESC', ''), id='no-tiebreaker'),
    pytest.param(_WINDOW.replace('z.id DESC', 'z.id ASC'), id='smallest-id-on-tie'),
    pytest.param(_WINDOW.replace('z.id DESC', 'z.data ASC'), id='earliest-date-on-tie'),
    pytest.param(_WINDOW.replace('z.id DESC', 'z.data DESC'), id='latest-date-on-tie'),
    pytest.param(_WINDOW.replace('ROW_NUMBER()', 'RANK()').replace(', z.id DESC', ''),
                 id='all-tied-orders'),
    pytest.param(_WINDOW.replace('ORDER BY z.kwota DESC, z.id DESC', 'ORDER BY z.id DESC'),
                 id='largest-id-regardless-of-price'),
    pytest.param(_WINDOW.replace('FROM ranked r JOIN klienci k ON k.id = r.klient_id WHERE r.rn = 1',
                                 'FROM klienci k LEFT JOIN ranked r ON k.id = r.klient_id AND r.rn = 1'),
                 id='includes-customer-with-no-order'),
    pytest.param(_WINDOW.replace('PARTITION BY z.klient_id', 'PARTITION BY c.imie')
                 .replace('FROM zamowienia z', 'FROM zamowienia z JOIN klienci c ON c.id = z.klient_id'),
                 id='partitions-by-name-instead-of-id'),
    pytest.param(_WINDOW.replace('PARTITION BY z.klient_id', 'PARTITION BY c.imie, c.miasto')
                 .replace('FROM zamowienia z', 'FROM zamowienia z JOIN klienci c ON c.id = z.klient_id'),
                 id='partitions-by-name-and-city-instead-of-id'),
    pytest.param(_WINDOW.replace('PARTITION BY z.klient_id ', ''), id='global-maximum'),
])
def test_sql_max_order_by_client_rejects_wrong_partition_or_tiebreak(query):
    score, detail = _score(query)
    assert score == 0.0, detail


def test_sql_max_order_by_client_reference():
    task = get_task('dane-sql-cte')
    assert task is not None
    reference = reference_solution(task)
    assert reference is not None
    score, detail = _evaluate(task, reference)
    assert score == 1.0, detail
