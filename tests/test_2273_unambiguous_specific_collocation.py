"""test_2273_unambiguous_specific_collocation — wyodrębnione z tests/test_staged_shard06_final_test_f0287.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import importlib.util
import sys
from pathlib import Path

root=Path(__file__).resolve().parents[1]/'localbench/tasks'


def load(name):
 spec=importlib.util.spec_from_file_location('localbench.tasks._stage_'+name,root/(name+'.py'))
 obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj


def test_unambiguous_specific_collocation():
 prior=sys.modules.get('localbench.tasks._internal.english_review')
 sys.modules['localbench.tasks._internal.english_review']=load('_internal/english_review')
 try:
  p=next(root.rglob('*_en-collocations_*.py'))
  spec=importlib.util.spec_from_file_location('localbench.tasks._stage_collocations',p)
  mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
  t=mod._T[0]
  load('_internal/uzupelnienia').attach([t])
  assert 'good ___ maths' in t.prompt
  assert _evaluate(t,'1) on, 2) of, 3) at, 4) in')[0]==1
  assert _evaluate(t,'1) on, 2) of, 3) with, 4) in')[0]==0
  assert _evaluate(t,t.solution)[0]==1
  assert _evaluate(t,t.prompt)[0]<.5
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._internal.english_review',None)
  else:sys.modules['localbench.tasks._internal.english_review']=prior

