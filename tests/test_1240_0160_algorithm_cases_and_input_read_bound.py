"""test_1240_0160_algorithm_cases_and_input_read_bound — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0160_algorithm_cases_and_input_read_bound():
    linear = 'def bsearch(xs, target):\n    for i, value in enumerate(xs):\n        if value == target: return i\n    return -1'
    cases = [
        ('alg-binary-search-kod', linear, 0.5),
        ('alg-merge-sort-kod', get_task('alg-merge-sort-kod').solution.replace('left[i] <= right[j]', 'left[i] < right[j]'), 0),
        ('alg-merge-sort-kod', 'def merge_sort(xs):\n    xs.sort()\n    return xs', 0),
        ('alg-onp-kod', get_task('alg-onp-kod').solution.replace('stack.append(a - b)', 'stack.append(a + b)'), 0),
        ('vec-kod-skalarny', get_task('vec-kod-skalarny').solution.replace('len(a) != len(b)', 'len(a) > len(b)'), 0),
    ]
    for key, bad, expected in cases:
        t = get_task(key)
        assert _evaluate(t, '```python\n' + t.solution + '\n```')[0] == 1, key
        assert _evaluate(t, '```python\n' + bad + '\n```')[0] == expected, key

