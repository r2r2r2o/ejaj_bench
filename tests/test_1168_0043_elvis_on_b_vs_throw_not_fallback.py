"""test_1168_0043_elvis_on_b_vs_throw_not_fallback — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0043_elvis_on_b_vs_throw_not_fallback(monkeypatch):
    from localbench import native_ext
    task = get_task('kt-null-safety')
    monkeypatch.setattr(native_ext, 'run_kotlin', lambda code: {'passed': True, 'output': '6\n7' if '"siedemn"' in code else '-1\n3'})
    fallback = task.solution.replace('requireNotNull(b).length', '(b ?: "inne").length')
    throwing = task.solution.replace('requireNotNull(b).length', '(b ?: error("brak")).length')
    assert _evaluate(task, '```kotlin\n' + fallback + '\n```')[0] == 0
    assert _evaluate(task, '```kotlin\n' + throwing + '\n```')[0] == 1

