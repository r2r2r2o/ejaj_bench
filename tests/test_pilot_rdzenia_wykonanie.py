from textwrap import indent

import pytest

from localbench.quality import _evaluate
from localbench.sandbox import exec_policy
from localbench.tasks import get_task
from localbench.v3.reference import reference_solution

pytestmark = pytest.mark.toolchain

_JOIN = '''SELECT k.imie, SUM(z.kwota) AS suma FROM zamowienia z
JOIN klienci k ON k.id=z.klient_id GROUP BY k.id HAVING COUNT(*) >= 2 ORDER BY suma DESC'''
_CITY = '''SELECT k.miasto, COUNT(*) AS liczba_zamowien FROM zamowienia z
JOIN klienci k ON z.klient_id=k.id GROUP BY k.miasto HAVING COUNT(*) > 2
ORDER BY liczba_zamowien DESC'''
_ANAGRAMS = '''def group_anagrams(words):
    groups = {}
    for word in sorted(words):
        groups.setdefault(frozenset(word), []).append(word)
    return sorted(groups.values())'''


@pytest.fixture(scope='module', autouse=True)
def isolated_worker():
    policy = exec_policy()
    if policy['mode'] != 'isolated' or policy['unsafe_override']:
        pytest.skip('wymaga zweryfikowanej izolacji bez LOCALBENCH_UNSAFE_EXEC')


@pytest.mark.parametrize(('key', 'answer'), [
    ('kod-anagramy', f'```python\n{_ANAGRAMS}\n```'),
    ('dane-sql-join', f"```sql\n{_JOIN.replace('GROUP BY k.id', 'GROUP BY k.imie')}\n```"),
    ('dane-sql-join', f"```sql\n{_JOIN.replace('AS suma', 'AS total').replace('BY suma DESC', 'BY total DESC')}\n```"),
    ('dane-sql-join', f"```sql\n{_JOIN.replace('k.imie,', 'k.imie AS name,')}\n```"),
    ('dane-sql-grupowanie', f"```sql\n{_CITY.replace('GROUP BY k.miasto', 'GROUP BY k.id')}\n```"),
    ('dane-sql-grupowanie', f"```sql\n{_CITY.replace('DESC', 'ASC')}\n```"),
    ('dane-sql-grupowanie', f"```sql\n{_CITY.replace('liczba_zamowien', 'n')}\n```"),
    ('dane-sql-grupowanie', f"```sql\n{_CITY.replace('k.miasto,', 'k.miasto AS city,')}\n```"),
])
def test_pilot_exec_rejects_wrong_result_or_explicit_column_name(key, answer):
    task = get_task(key)
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score == 0.0, detail


@pytest.mark.parametrize(('key', 'query'), [
    pytest.param('dane-sql-join', _JOIN.rsplit('ORDER BY', 1)[0], id='join-no-order'),
    pytest.param('dane-sql-join', _JOIN.replace('suma DESC', 'k.id ASC'), id='join-id-asc'),
    pytest.param('dane-sql-join', _JOIN.replace('suma DESC', 'k.id DESC'), id='join-id-desc'),
    pytest.param('dane-sql-join', _JOIN.replace('suma DESC', 'k.imie ASC'), id='join-name-asc'),
    pytest.param('dane-sql-join', _JOIN.replace('suma DESC', 'k.imie DESC'), id='join-name-desc'),
    pytest.param('dane-sql-join', _JOIN.replace('GROUP BY k.id', 'GROUP BY k.miasto'),
                 id='join-group-by-city'),
    pytest.param('dane-sql-grupowanie', _CITY.rsplit('ORDER BY', 1)[0], id='city-no-order'),
    pytest.param('dane-sql-grupowanie', _CITY.replace('liczba_zamowien DESC', 'k.miasto ASC'),
                 id='city-name-asc'),
    pytest.param('dane-sql-grupowanie', _CITY.replace('liczba_zamowien DESC', 'k.miasto DESC'),
                 id='city-name-desc'),
])
def test_pilot_sql_rejects_accidentally_ordered_or_grouped_rows(key, query):
    task = get_task(key)
    assert task is not None
    score, detail = _evaluate(task, f'```sql\n{query}\n```')
    assert score == 0.0, detail


@pytest.mark.parametrize(('key', 'alter'), [
    pytest.param('kod-fizzbuzz', lambda code: code, id='no-fence'),
    pytest.param('kod-anagramy', lambda code: f'Oto funkcja.\n```python\n{code}\n```', id='prose-before'),
    pytest.param('kod-anagramy', lambda code: f'```python\n{code}\n```\nKoniec.', id='prose-after'),
    pytest.param('kod-fizzbuzz', lambda code: f'```python\n{code}\n', id='unterminated'),
    pytest.param('kod-fizzbuzz', lambda code: f'```python\n{code}\n```\n```python\npass\n```',
                 id='two-fences'),
    pytest.param('kod-fizzbuzz', lambda code: f'    ```python\n{code}\n```', id='four-space-open'),
    pytest.param('kod-fizzbuzz', lambda code: f'\t```python\n{code}\n```', id='tab-open'),
])
def test_pilot_exec_requires_one_complete_python_block_and_no_prose(key, alter):
    task = get_task(key)
    assert task is not None and task.solution
    score, detail = _evaluate(task, alter(task.solution.strip()))
    assert score == 0.0, detail


@pytest.mark.parametrize(('key', 'padding', 'fence'), [
    ('kod-fizzbuzz', '  ', '```python'),
    ('kod-anagramy', '   ', '```` python'),
])
def test_pilot_exec_accepts_markdown_fence_indentation(key, padding, fence):
    task = get_task(key)
    assert task is not None and task.solution
    code = indent(task.solution.strip(), padding)
    closing = fence.split('python')[0].strip()
    answer = f' \n{padding}{fence}\n{code}\n{padding}{closing}\n '
    score, detail = _evaluate(task, answer.replace('\n', '\r\n'))
    assert score == 1.0, detail


@pytest.mark.parametrize('key', ['kod-anagramy', 'kod-fizzbuzz', 'dane-sql-join', 'dane-sql-grupowanie'])
def test_pilot_exec_reference_still_passes(key):
    task = get_task(key)
    assert task is not None
    reference = reference_solution(task)
    assert reference is not None
    score, detail = _evaluate(task, reference)
    assert score == 1.0, detail
