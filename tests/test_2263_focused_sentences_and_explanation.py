"""test_2263_focused_sentences_and_explanation — wyodrębnione z tests/test_staged_shard06_final_test_f0269_cleft.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import sys
import importlib.util
import pytest
from pathlib import Path

root=Path(__file__).resolve().parents[1]/'localbench/tasks'


def load(n):
 s=importlib.util.spec_from_file_location('localbench.tasks._probe_'+n,root/(n+'.py'))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


@pytest.fixture
def task():
 prior=sys.modules.get('localbench.tasks._internal.cleft_review');sys.modules['localbench.tasks._internal.cleft_review']=load('_internal/cleft_review')
 old_grpc=sys.modules.get('localbench.tasks._internal.grpc_review')
 spec=importlib.util.spec_from_file_location('localbench.tasks._internal.grpc_review',root/'_internal/grpc_review.py')
 grpc=importlib.util.module_from_spec(spec);spec.loader.exec_module(grpc);sys.modules['localbench.tasks._internal.grpc_review']=grpc
 try:
  p=next(root.rglob('*_en-u-cleft-sentences_*.py'))
  s=importlib.util.spec_from_file_location('localbench.tasks._probe_cleft',p)
  m=importlib.util.module_from_spec(s);s.loader.exec_module(m);yield m._T[0]
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._internal.cleft_review',None)
  else:sys.modules['localbench.tasks._internal.cleft_review']=prior
  if old_grpc is None:sys.modules.pop('localbench.tasks._internal.grpc_review',None)
  else:sys.modules['localbench.tasks._internal.grpc_review']=old_grpc


def test_focused_sentences_and_explanation(task):
 good='It was the manager that approved the budget. It was the budget that the manager approved. These cleft sentences preserve the original proposition, but foreground the person in the first and the object in the second.'
 different='It was the manager that rejected the budget. It was the budget that the manager approved. These preserve the original proposition and focus on person and object.'
 partial='It was the manager who approved the budget. It was the manager who approved the budget. Same meaning, different focus.'
 for x in (good,task.solution): assert _evaluate(task,x)[0]==1,(x,_evaluate(task,x))
 reverse='It was the budget that the manager approved. It was the manager who approved the budget. Same meaning, different focus.'
 for x in (different,partial,reverse,task.prompt): assert _evaluate(task,x)[0]<2/3,(x,_evaluate(task,x))

