"""test_1559_active_reference_scores_full_on_changed_text_evaluator — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_references import REFERENCES
from localbench.tasks._internal.shard08_semantic import RUBRICS
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',sorted(set(REFERENCES)|set(RUBRICS)))
def test_active_reference_scores_full_on_changed_text_evaluator(key):
 t=get_task(key)
 if t.kind!='text' or t.test_code or getattr(t.evaluator,'requires_exec',False):pytest.skip('osobny test workera')
 assert _evaluate(t,t.solution or t.expect)[0]==1

