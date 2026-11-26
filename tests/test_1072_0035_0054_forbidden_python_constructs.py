"""test_1072_0035_0054_forbidden_python_constructs — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,bad', [
    ('debug-kolejka', 'def reverse_list(xs):\n    return list(reversed(xs))'),
    ('debug-kolejka', 'def reverse_list(xs):\n    return xs[ : : -1 ]'),
    ('logika-bitowe', 'def count_bits(n):\n    return n.bit_count()'),
    ('logika-bitowe', 'def count_bits(n):\n    return bin(n).count("1")'),
])
def test_0035_0054_forbidden_python_constructs(key, bad):
    task = get_task(key)
    assert _evaluate(task, '```python\n' + bad + '\n```')[0] == 0
    assert _evaluate(task, '```python\n' + task.solution + '\n```')[0] == 1
    assert _evaluate(task, '```python\n# reversed bin bit_count [::-1]\n' + task.solution + '\n```')[0] == 1

