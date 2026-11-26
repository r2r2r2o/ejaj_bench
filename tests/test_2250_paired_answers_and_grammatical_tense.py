"""test_2250_paired_answers_and_grammatical_tense — wyodrębnione z tests/test_staged_shard06_final_test_f0263_phrasal.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import sys
import pytest
import importlib.util
from pathlib import Path

root=Path(__file__).resolve().parents[1]/'localbench/tasks'


def load(name):
 spec=importlib.util.spec_from_file_location('localbench.tasks._staged_'+name,root/(name+'.py'))
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def load_key(key):
 p=next(root.rglob(f'*_{key}_*.py'))
 spec=importlib.util.spec_from_file_location('localbench.tasks._staged_'+key,p)
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


@pytest.fixture
def staged_task():
 prior=sys.modules.get('localbench.tasks._internal.english_review')
 sys.modules['localbench.tasks._internal.english_review']=load('_internal/english_review')
 try:
  t=load_key('en-phrasal')._T[0]
  load('_internal/uzupelnienia').attach([t]);yield t
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._internal.english_review',None)
  else:sys.modules['localbench.tasks._internal.english_review']=prior


def test_paired_answers_and_grammatical_tense(staged_task):
 t=staged_task
 for answer in ['1) determine, 2) postponed, 3) abandoned', '1) identify\n2) delayed\n3) relinquished']:
  assert _evaluate(t,answer)[0]==1,(answer,_evaluate(t,answer))
 for answer in ['1) abandon, 2) determine, 3) postpone',
                '1) determine, 2) postpone, 3) abandon',
                '1) determine, 2) postponed, 3) abandonedly',
                '1) determine, 2) postponed, 3) abandoned, 3) relinquished',t.prompt]:
  assert _evaluate(t,answer)[0]==0,(answer,_evaluate(t,answer))
 assert _evaluate(t,t.solution)[0]==1

