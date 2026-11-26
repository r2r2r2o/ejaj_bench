"""test_1159_0043_direct_fallback_for_b_is_rejected — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0043_direct_fallback_for_b_is_rejected(monkeypatch):
    from localbench import native_ext
    task = get_task('kt-null-safety')
    monkeypatch.setattr(native_ext, 'run_kotlin', lambda code: {'passed': True, 'output': '6\n7' if '"siedemn"' in code else '-1\n3'})
    bad = task.solution.replace('requireNotNull(b).length', 'b?.length ?: 0')
    assert _evaluate(task, '```kotlin\n' + bad + '\n```')[0] == 0
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n// b?.length ?: 0\n```')[0] == 1
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n```')[0] == 1

