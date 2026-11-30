"""B148: fikcyjne sekrety w kluczach i wyjątkach nie trafiają do powodów."""
from copy import deepcopy
import json,pytest
from localbench.v3.replicate_reporter import ReplicateComparisonReporter

SECRET='FIKCYJNY_SEKRET\n<<<FAKE>>>'

def document():
 def model(name):
  return {'name':name,'quality':{'tasks':[{'key':key,'level':1,'replicas':[{'replica_id':1,'score':0},{'replica_id':2,'score':1}]} for key in (SECRET,'fake-2')]}}
 return {'models':[model('A'),model('B')]}

@pytest.mark.parametrize('case,expected',[
 ('duplicate','duplikat'),('task_error','bledny rekord'),('level','level'),
 ('too_few','repliki'),('rep_not_object','replika'),('rep_id_type','identyfikator'),
 ('rep_id_duplicate','identyfikatora'),('level_mismatch','level'),('id_mismatch','identyfikatorow'),
])
def test_bledy_klucza_nie_ujawniaja_tresci(case,expected):
 d=document();a,b=(m['quality']['tasks'] for m in d['models']);row=a[0]
 if case=='duplicate':a.append(deepcopy(row))
 elif case=='task_error':row['error']=True
 elif case=='level':row['level']='invalid'
 elif case=='too_few':row['replicas']=row['replicas'][:1]
 elif case=='rep_not_object':row['replicas'][0]=None
 elif case=='rep_id_type':row['replicas'][0]['replica_id']=[]
 elif case=='rep_id_duplicate':row['replicas'][1]['replica_id']=1
 elif case=='level_mismatch':b[0]['level']=2
 elif case=='id_mismatch':b[0]['replicas'][0]['replica_id']=8
 before=deepcopy(d)
 r=ReplicateComparisonReporter(pairing='paired_id',bootstrap_reps=100).aggregate(d)
 assert not r['dostepne'] and expected in r['powod'] and SECRET not in json.dumps(r,ensure_ascii=False)
 assert 'FIKCYJNY_SEKRET' not in r['powod'] and d==before


def test_nieoczekiwany_wyjatek_nie_odzwierciedla_tresci(monkeypatch):
 reporter=ReplicateComparisonReporter(bootstrap_reps=100)
 def boom(_doc):raise ValueError(SECRET)
 monkeypatch.setattr(reporter,'_aggregate',boom)
 r=reporter.aggregate(document())
 assert not r['dostepne'] and 'FIKCYJNY_SEKRET' not in str(r)


def test_poprawny_raport_nadal_zawiera_jawne_nazwy_modeli():
 r=ReplicateComparisonReporter(bootstrap_reps=100).aggregate(document())
 assert r['dostepne'] and r['para']==['A','B'] and r['publishable'] is False
