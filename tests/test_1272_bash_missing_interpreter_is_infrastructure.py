"""test_1272_bash_missing_interpreter_is_infrastructure — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
import subprocess

def test_bash_missing_interpreter_is_infrastructure(monkeypatch):
    import subprocess
    from localbench import sandbox
    from localbench.quality import LLMError
    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)
    monkeypatch.setattr(sandbox, 'worker_run', lambda *a, **kw: subprocess.CompletedProcess(a[0], 1, '', 'COM+ launch error'))
    with pytest.raises(LLMError, match='INFRASTRUKTURA'):
        _evaluate(get_task('linux-bash-real-rename'), 'echo OK')

