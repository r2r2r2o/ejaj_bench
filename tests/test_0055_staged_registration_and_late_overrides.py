"""test_0055_staged_registration_and_late_overrides — wyodrębnione z tests/test_audit_en_grammar.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import sys
from pathlib import Path
from localbench.quality import _evaluate
import importlib.util

p=Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/english_review.py'


s=importlib.util.spec_from_file_location('localbench.tasks._f0262_probe',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)


s=importlib.util.spec_from_file_location('localbench.tasks._f0262_probe',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)


s=importlib.util.spec_from_file_location('localbench.tasks._f0262_probe',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)


def test_staged_registration_and_late_overrides():
 import sys
 root=Path(__file__).resolve().parents[1]/'localbench/tasks'
 def load(name):
  spec=importlib.util.spec_from_file_location('localbench.tasks._stage_'+name,root/(name+'.py'))
  obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj
 prior=sys.modules.get('localbench.tasks._internal.english_review')
 sys.modules['localbench.tasks._internal.english_review']=m
 try:
  p=next(Path(root).rglob('*_en-grammar-tense_*.py'))
  spec=importlib.util.spec_from_file_location('localbench.tasks._stage_lang_en_grammar',p)
  lang=importlib.util.module_from_spec(spec);spec.loader.exec_module(lang)
  task=lang._T[0]
  groups=load('_internal/grupy_ocena');supplement=load('_internal/uzupelnienia')
  supplement.attach([task]);groups.attach([task])
  assert task.evaluator is m.tense
  assert _evaluate(task,task.solution)[0]==1
  assert 'has gone' not in task.solution.lower()
  assert _evaluate(task,'She has gone to the store yesterday.\nRule: Use the present perfect with yesterday.')[0]==0
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._internal.english_review',None)
  else:sys.modules['localbench.tasks._internal.english_review']=prior

