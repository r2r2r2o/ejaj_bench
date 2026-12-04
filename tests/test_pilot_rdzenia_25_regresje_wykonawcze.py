import pytest

from localbench.quality import _evaluate
from localbench.sandbox import exec_policy
from localbench.tasks import get_task
from localbench.v3.reference import reference_solution

pytestmark = pytest.mark.toolchain


@pytest.fixture(scope='module', autouse=True)
def isolated_worker():
    policy = exec_policy()
    if policy['mode'] != 'isolated' or policy['unsafe_override']:
        pytest.skip('wymaga zweryfikowanej izolacji bez LOCALBENCH_UNSAFE_EXEC')


@pytest.mark.parametrize(('key', 'alter'), [
    ('kod-bisekcja', lambda ref: ref.split('\n', 1)[1].rsplit('```', 1)[0]),
    ('kod-parser-csv', lambda ref: f'Oto funkcja:\n{ref}'),
    ('kod-lru', lambda ref: ref + '\nTak działa pamięć podręczna.'),
    ('dane-sql-cte', lambda ref: ref.split('\n', 1)[1].rsplit('```', 1)[0]),
    ('dane-sql-cte', lambda ref: f'{ref}\n```sql\nSELECT 1;\n```'),
    ('dane-sql-cte', lambda ref: ref.rsplit('```', 1)[0]),
])
def test_required_single_fence_is_enforced(key, alter):
    task = get_task(key)
    assert task is not None
    reference = reference_solution(task)
    assert reference is not None
    assert _evaluate(task, reference)[0] == 1.0
    score, detail = _evaluate(task, alter(reference))
    assert score == 0.0, detail
    assert 'jeden kompletny blok' in detail


def test_lru_existing_key_write_refreshes_eviction_order():
    task = get_task('kod-lru')
    assert task is not None
    reference = reference_solution(task)
    assert reference and 'if key in self.data:\n            self.data.move_to_end(key)' in reference
    mutant = reference.replace('        if key in self.data:\n            self.data.move_to_end(key)\n', '')
    assert _evaluate(task, reference)[0] == 1.0
    score, detail = _evaluate(task, mutant)
    assert score == 0.0, detail
    assert 'AssertionError' in detail


def test_csv_record_preserves_whitespace_inside_fields():
    task = get_task('kod-parser-csv')
    assert task is not None
    reference = reference_solution(task)
    assert reference and '    out.append(field)\n    return out' in reference
    mutant = reference.replace('    return out', '    return [value.strip() for value in out]')
    assert _evaluate(task, reference)[0] == 1.0
    score, detail = _evaluate(task, mutant)
    assert score == 0.0, detail
    assert 'AssertionError' in detail
