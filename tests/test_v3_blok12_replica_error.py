"""B121: jawny błąd repliki nie jest kompletnym wynikiem zero."""
from copy import deepcopy
import pytest
from localbench.v3.replicate_reporter import ReplicateComparisonReporter


def fixture():
 def model(name):
  return {'name':name,'quality':{'tasks':[{'key':f'k{i}','level':1,'replicas':[{'replica_id':j,'score':0.0} for j in (1,2)]} for i in (1,2)]}}
 return {'models':[model('A'),model('B')]}

@pytest.mark.parametrize('pairing',['independent','paired_id'])
@pytest.mark.parametrize('error',[True,'FIKCYJNY_SEKRET_TIMEOUT',{'error':1},1])
def test_jawny_blad_repliki_blokuje_raport(pairing,error):
 d=fixture();d['models'][0]['quality']['tasks'][0]['replicas'][0]['error']=error;before=deepcopy(d)
 result=ReplicateComparisonReporter(pairing=pairing,bootstrap_reps=100).aggregate(d)
 assert not result['dostepne'] and result['repliki_wymagane']
 assert 'FIKCYJNY_SEKRET_TIMEOUT' not in str(result)
 assert d==before

@pytest.mark.parametrize('pairing',['independent','paired_id'])
@pytest.mark.parametrize(('model','task','replica'),[(0,0,0),(0,1,1),(1,0,1),(1,1,0)])
def test_blad_gdziekolwiek_blokuje_calosc(pairing,model,task,replica):
 d=fixture();d['models'][model]['quality']['tasks'][task]['replicas'][replica]['error']='timeout'
 assert not ReplicateComparisonReporter(pairing=pairing,bootstrap_reps=100).aggregate(d)['dostepne']

@pytest.mark.parametrize('error',[None,False,'',0])
def test_brak_bledu_nie_blokuje(error):
 d=fixture();d['models'][0]['quality']['tasks'][0]['replicas'][0]['error']=error
 result=ReplicateComparisonReporter(bootstrap_reps=100).aggregate(d)
 assert result['dostepne'] and result['delta_pp']==0 and result['publishable'] is False
