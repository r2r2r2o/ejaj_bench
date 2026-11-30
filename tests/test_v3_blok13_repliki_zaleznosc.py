"""B142: jawne ograniczenie resamplingu tasków przy replikach."""
import pytest
from localbench.v3.replicate_reporter import ReplicateComparisonReporter

@pytest.mark.parametrize('pairing',['independent','paired_id'])
def test_uwaga_rozdziela_task_i_decode_only(pairing):
 data={'models':[{'name':name,'quality':{'tasks':[
    {'key':f'fake-{i}','level':1,'replicas':[{'replica_id':str(j),'score':((i+j+offset)%3)/2} for j in range(2)]}
    for i in range(3)]}} for name,offset in [('A',0),('B',1)]]}
 r=ReplicateComparisonReporter(pairing=pairing,bootstrap_reps=100).aggregate(data)
 assert r['dostepne'] is True and r['publishable'] is False
 note=' '.join(r['uwagi']).lower()
 assert 'zaleznosc miedzy taskami' in note and 'pojedyncze taski' in note
 assert 'decode-only' in note and 'ustalone taski' in note
