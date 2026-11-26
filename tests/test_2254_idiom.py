"""test_2254_idiom — wyodrębnione z tests/test_staged_shard06_final_test_f0264_f0266.py (podział P5: jeden test = jeden plik).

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


def test_idiom(tasks):
 t=tasks['en-idiom']
 good='To bite the bullet means to face an unpleasant task. At work, our team bit the bullet and told the client about the delay.'
 bad='To bite the bullet means to accept and face an unpleasant or difficult task.'
 assert _evaluate(t,good)[0]==1, _evaluate(t,good)
 assert _evaluate(t,bad)[0]==.5
 assert _evaluate(t,t.solution)[0]==1, _evaluate(t,t.solution)
 assert _evaluate(t,t.prompt)[0]<.5

