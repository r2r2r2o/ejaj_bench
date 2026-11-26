"""test_2258_email_still_unresolved — wyodrębnione z tests/test_staged_shard06_final_test_f0264_f0266.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import sys
import importlib.util
import pytest
from pathlib import Path

root=Path(__file__).resolve().parents[1]/'localbench/tasks'


def load(name):
 s=importlib.util.spec_from_file_location('localbench.tasks._probe_'+name,root/(name+'.py'))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


@pytest.fixture
def tasks():
 prior=sys.modules.get('localbench.tasks._internal.english_review');sys.modules['localbench.tasks._internal.english_review']=load('_internal/english_review')
 try:
  class _Lazy(dict):
    def __missing__(self,key):
      p=next(root.rglob(f'*_{key}_*.py'))
      s=importlib.util.spec_from_file_location('localbench.tasks._probe_'+key,p)
      m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
      t=m._T[0];load('_internal/uzupelnienia').attach([t]);self[key]=t;return t
  yield _Lazy()
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._internal.english_review',None)
  else:sys.modules['localbench.tasks._internal.english_review']=prior


def test_email_still_unresolved(tasks):
 t=tasks['en-register']
 a='Dear Team, our build is failing and the issue is not resolved; we remain blocked. Could you please investigate promptly? Thank you.'
 assert _evaluate(t,a)[0]==1,_evaluate(t,a)

