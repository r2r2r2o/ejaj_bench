"""test_1154_0045_kotlin_function_boundaries_are_checked — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0045_kotlin_function_boundaries_are_checked(monkeypatch):
    from localbench import native_ext
    task = get_task('kt-when-wyrazenie')
    calls = []
    def runner(code, timeout_s=40, main_class=None):
        calls.append((code, main_class))
        if main_class is None:
            return {'passed': True, 'output': 'celujacy\ndostateczny'}
        if 'punkty >= 70' not in code:
            return {'passed': True, 'output': 'dostateczny\n' * 12}
        return {'passed': True, 'output': '\n'.join(['ndst'] * 3 + ['dostateczny'] * 3 + ['dobry'] * 3 + ['celujacy'] * 3)}
    monkeypatch.setattr(native_ext, 'run_kotlin', runner)
    bad = 'fun ocena(punkty: Int): String = if(punkty >= 90) "celujacy" else "dostateczny"\nfun main() { println(ocena(95)); println(ocena(60)) }'
    assert _evaluate(task, '```kotlin\n' + bad + '\n```')[0] == 0
    assert calls[-1][1] == '__LocalbenchOcenaProbe'
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n```')[0] == 1
    assert 'listOf(-1, 0, 49, 50, 51, 69, 70, 71, 89, 90, 91, 100)' in calls[-1][0]

