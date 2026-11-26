"""test_1071_0043_kotlin_reference_avoids_second_fallback — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

def _require_kotlinc():
    """Skip zamiast fail, gdy brak toolchainu Kotlin — jak test_0045_real_*."""
    from localbench.native_ext import toolchain_status
    if not toolchain_status()['kotlin']['ok']:
        pytest.skip('brak kompilatora Kotlin/JVM')


def test_0043_kotlin_reference_avoids_second_fallback():
    _require_kotlinc()
    task = get_task('kt-null-safety')
    assert 'println(requireNotNull(b).length)' in task.solution
    assert 'b?.length ?:' not in task.solution
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n```')[0] == 1

