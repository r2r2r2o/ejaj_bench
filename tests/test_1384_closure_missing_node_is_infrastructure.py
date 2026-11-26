"""test_1384_closure_missing_node_is_infrastructure — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

def test_closure_missing_node_is_infrastructure(monkeypatch):
    import shutil
    from localbench.quality import LLMError
    task=get_task('js-closure')
    assert getattr(task.evaluator,'requires_exec',False)
    original=shutil.which
    monkeypatch.setattr(shutil,'which',lambda name,*a,**kw: None if name=='node' else original(name,*a,**kw))
    with pytest.raises(LLMError, match='INFRASTRUKTURA'):
        _evaluate(task,task.solution)

