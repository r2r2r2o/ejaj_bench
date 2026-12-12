"""test_1243_0162_stdout_is_separate_from_rpc_assertions — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import copy
from localbench.tasks import get_task

def test_0162_stdout_is_separate_from_rpc_assertions(monkeypatch):
    import copy
    import localbench.quality as quality
    task = copy.copy(get_task('u-top-python-hanoi'))
    task.test_code = 'assert hanoi(1) == 1'
    task.expected_stdout = ['1']
    calls = []
    def run(code, test_code, data_files):
        calls.append(test_code)
        if test_code:
            return {'passed': True, 'output': '[asercje: 1] PASS', 'returncode': 0}
        return {'passed': False, 'output': '1', 'returncode': 0}
    monkeypatch.setattr(quality, '_run_python', run)
    assert quality._ocen_blok_python(task, 'def hanoi(n): return 1')[0] == 1
    assert calls == [task.test_code, None]
    calls.clear()
    def fail(code, test_code, data_files):
        calls.append(test_code)
        return {'passed': False, 'output': 'błąd asercji', 'returncode': 0}
    monkeypatch.setattr(quality, '_run_python', fail)
    assert quality._ocen_blok_python(task, 'def hanoi(n): return 0')[0] == 0
    assert calls == [task.test_code, None]

