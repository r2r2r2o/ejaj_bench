"""test_1368_edge_zero_marked_executable_and_missing_node_is_infrastructure — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

def test_edge_zero_marked_executable_and_missing_node_is_infrastructure(monkeypatch):
    import shutil
    from localbench.native_ext import ToolchainMissing
    from localbench.quality import LLMError
    task=get_task('edge-falsy-zero')
    assert getattr(task.evaluator,'requires_exec',False)
    original=shutil.which
    monkeypatch.setattr(shutil,'which',lambda name,*a,**kw: None if name=='node' else original(name,*a,**kw))
    with pytest.raises(ToolchainMissing):
        task.evaluator(task.solution)
    with pytest.raises(LLMError, match='INFRASTRUKTURA'):
        _evaluate(task,task.solution)

