"""test_0065_original_is_below_threshold_and_reference_passes — wyodrębnione z tests/test_audit_git_original.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json
import os
import subprocess
import localbench.sandbox as sandbox

CASES=json.loads((Path(__file__).parent/'f0144_original.json').read_text())


@pytest.fixture
def trusted_git_adapter(monkeypatch):
    monkeypatch.setattr(sandbox,'require_host_isolation',lambda:None)
    def run(argv, cwd, timeout, env, **kw):
        return subprocess.run(argv,cwd=cwd,env={**os.environ,**env,'PATH':os.defpath},capture_output=True,text=True,timeout=timeout)
    monkeypatch.setattr(sandbox,'worker_run',run)


@pytest.mark.parametrize('case',CASES,ids=lambda x:x['key'])
def test_original_is_below_threshold_and_reference_passes(case,trusted_git_adapter):
    task=get_task(case['key'])
    bad=_evaluate(task,case['answer'])
    good=_evaluate(task,'```bash\n'+task.solution+'\n```')
    assert bad[0]<2/3, bad
    assert good[0]==1, good

