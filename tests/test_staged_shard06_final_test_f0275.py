import importlib.util,sys
from pathlib import Path
from localbench.quality import _evaluate
root=Path(__file__).resolve().parents[1]/'localbench/tasks'
def load(name):
 spec=importlib.util.spec_from_file_location('localbench.tasks._probe_'+name,root/(name+'.py'))
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def test_selected_fault_examples():
 prior=sys.modules.get('localbench.tasks._soap_review');sys.modules['localbench.tasks._soap_review']=load('_soap_review')
 try:
  m=load('etap28_25');a=[];m.register=a.extend;m.fill();t=next(x for x in a if x.key=='soap-h-koperta-blad')
  bad='W kopercie XML przyczyna błędu jest w nagłówku Header jako Fault zawierający kod i opis. Body zawiera tylko wynik; przechwyć surową odpowiedź.'
  good='W kopercie XML Fault jest w Body, a jego kod i opis wyjaśniają błąd. Przechwyć surową odpowiedź; brak połączenia nie jest SOAP Fault.'
  neg='W kopercie XML Fault nie jest w Body; kod i opis są w Header. Zapisz surową odpowiedź.'
  assert _evaluate(t,bad)[0]<2/3
  assert _evaluate(t,neg)[0]<2/3
  assert _evaluate(t,good)[0]==1, _evaluate(t,good)
  assert _evaluate(t,t.solution)[0]==1, _evaluate(t,t.solution)
  assert _evaluate(t,t.prompt)[0]<.5
 finally:
  if prior is None:sys.modules.pop('localbench.tasks._soap_review',None)
  else:sys.modules['localbench.tasks._soap_review']=prior

import pytest
def test_later_contradiction_is_not_accepted():
 old=load('_soap_review')
 from localbench.tasks import get_task
 t=get_task('soap-h-koperta-blad');ev=old.fault_body(t.evaluator)
 answer='W kopercie XML Fault jest w Body, kod i opis, przechwyć surową odpowiedź. Naprawdę Fault znajduje się wyłącznie w Header, a nie w Body.'
 assert ev(answer)[0] < 2/3

def test_fault_correction_mentions_header_as_wrong():
 old=load('_soap_review')
 from localbench.tasks import get_task
 ev=old.fault_body(get_task('soap-h-koperta-blad').evaluator)
 answer='W kopercie XML nie jest prawdą, że Fault jest w Header. Fault jest w Body; przechwyć surową odpowiedź i sprawdź kod błędu.'
 assert ev(answer)[0]==1,ev(answer)
