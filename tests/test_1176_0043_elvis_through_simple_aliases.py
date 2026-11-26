"""test_1176_0043_elvis_through_simple_aliases — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('second', [
    'val x: String? = b\n    println(x?.length ?: 0)',
    'val n: Int? = b?.length\n    println(n ?: 0)',
    'val x = b\n    val n = x?.length\n    println(n ?: 0)',
    'val x = b\n    println((x ?: "kot").length)',
])
def test_0043_elvis_through_simple_aliases(second):
    task = get_task('kt-null-safety')
    code = task.solution.replace('println(requireNotNull(b).length)', second)
    assert _evaluate(task, '```kotlin\n' + code + '\n```')[0] == 0

