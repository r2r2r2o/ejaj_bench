"""test_2267_selected_fault_examples — wyodrębnione z tests/test_staged_shard06_final_test_f0275.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import importlib.util
import sys
from pathlib import Path

root=Path(__file__).resolve().parents[1]/'localbench/tasks'


def load(name):
 spec=importlib.util.spec_from_file_location('localbench.tasks._probe_'+name,root/(name+'.py'))
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def test_selected_fault_examples():
 prior=sys.modules.get('localbench.tasks._internal.soap_review');sys.modules['localbench.tasks._internal.soap_review']=load('_internal/soap_review')
 try:
  p=next(root.rglob('*_soap-h-koperta-blad_*.py'))
  spec=importlib.util.spec_from_file_location('localbench.tasks._probe_soap',p)
  m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
  a=[];m.register=a.extend;m.fill();t=next(x for x in a if x.key=='soap-h-koperta-blad')
  bad='W kopercie XML przyczyna błędu jest w nagłówku Header jako Fault zawierający kod i opis. Body zawiera tylko wynik; przechwyć surową odpowiedź.'
  good='W kopercie XML Fault jest w Body, a jego kod i opis wyjaśniają błąd. Przechwyć surową odpowiedź; brak połączenia nie jest SOAP Fault.'
  neg='W kopercie XML Fault nie jest w Body; kod i opis są w Header. Zapisz surową odpowiedź.'
  assert _evaluate(t,bad)[0]<2/3
  assert _evaluate(t,neg)[0]<2/3
  assert _evaluate(t,good)[0]==1, _evaluate(t,good)
  assert _evaluate(t,t.solution)[0]==1, _evaluate(t,t.solution)
  assert _evaluate(t,t.prompt)[0]<.5
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._internal.soap_review',None)
  else:sys.modules['localbench.tasks._internal.soap_review']=prior

