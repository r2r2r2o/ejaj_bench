"""test_1174_0010_dotnet_dispatch_uses_behavioral_runner — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0010_dotnet_dispatch_uses_behavioral_runner(monkeypatch):
    from localbench import csharp_linq
    seen = []
    def fake(code):
        seen.append(code)
        return {'passed': False, 'output': 'bad parity'}
    monkeypatch.setattr(csharp_linq, 'run_linq_cases', fake)
    task = get_task('cs-linq')
    assert _evaluate(task, task.solution, cs_compile=True)[0] == 0
    assert len(seen) == 1 and 'AverageEven' in seen[0]

