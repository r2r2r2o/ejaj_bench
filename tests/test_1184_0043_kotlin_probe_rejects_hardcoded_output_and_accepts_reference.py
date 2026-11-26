"""test_1184_0043_kotlin_probe_rejects_hardcoded_output_and_accepts_reference — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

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


def test_0043_kotlin_probe_rejects_hardcoded_output_and_accepts_reference():
    _require_kotlinc()
    task = get_task('kt-null-safety')
    hardcoded = task.solution.replace('println(a?.length ?: -1)', 'println(-1)').replace('println(requireNotNull(b).length)', 'println(3)')
    bad_a = task.solution.replace('println(a?.length ?: -1)', 'println(-1)')
    bad_b = task.solution.replace('println(requireNotNull(b).length)', 'println(3)')
    assert _evaluate(task, '```kotlin\n' + hardcoded + '\n```')[0] == 0
    assert _evaluate(task, '```kotlin\n' + bad_a + '\n```')[0] == 0
    assert _evaluate(task, '```kotlin\n' + bad_b + '\n```')[0] == 0
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n```')[0] == 1

