"""test_1177_0043_safe_alias_and_unrelated_elvis_are_allowed — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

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


def test_0043_safe_alias_and_unrelated_elvis_are_allowed():
    _require_kotlinc()
    task = get_task('kt-null-safety')
    safe = task.solution.replace('println(requireNotNull(b).length)',
        'val x = b\n    println(requireNotNull(x).length)')
    unrelated = task.solution.replace('println(requireNotNull(b).length)',
        'val other: String? = null\n    val ignored = other?.length ?: 0\n    println(requireNotNull(b).length)')
    assert _evaluate(task, '```kotlin\n' + safe + '\n```')[0] == 1
    assert _evaluate(task, '```kotlin\n' + unrelated + '\n```')[0] == 1

