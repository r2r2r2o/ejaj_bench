import pytest

from localbench.quality import _single_code_fence
from localbench.tasks import get_tasks


@pytest.mark.parametrize(('language', 'source'), [
    ('sql', 'SELECT imie\n  FROM klienci;'),
    ('python', 'def f():\n    return 1'),
])
def test_single_code_fence_handles_crlf_and_preserves_relative_indentation(language, source):
    parts = ['', f'  ````{language.upper()}', *('  ' + line for line in source.splitlines()), '  ````', '']
    assert _single_code_fence('\r\n'.join(parts), language) == source


def test_single_sql_fence_only_opted_in_for_current_task():
    assert {t.key for t in get_tasks() if t.sql_require_single_block} == {'dane-sql-cte'}
