"""test_0981_discount_submission_is_not_executed_by_the_parent — wyodrębnione z tests/test_main_executable_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import sys
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_discount_submission_is_not_executed_by_the_parent(monkeypatch):
    import builtins

    task = get_task('kod-test-jednostkowy')
    assert task is not None and task.solution
    marker = 'discount_candidate_only_marker'
    submission = marker + ' = True\n' + task.solution
    parent_execs = []
    original = builtins.exec

    def observe(source, *args, **kwargs):
        if isinstance(source, str) and marker in source:
            parent_execs.append(True)
        # Bez podanej przestrzeni nazw zachowujemy domyślny kontekst wywołania.
        if not args and not kwargs:
            import sys
            frame = sys._getframe(1)
            return original(source, frame.f_globals, frame.f_locals)
        return original(source, *args, **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(builtins, 'exec', observe)
        score, detail = _evaluate(task, submission)
    assert score == 1.0, detail
    assert not parent_execs

