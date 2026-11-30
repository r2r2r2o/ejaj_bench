"""B155: deklaracja protokołu nie zastępuje walidacji porównania."""
import copy
import pytest
from localbench.v3 import reporter
from localbench.tasks import TASKS


def doc(p1='two-channel-default',e1=True,p2='two-channel-default',e2=True):
 keys=[t.key for t in TASKS[:8]]
 def m(name,p,e,first):
  return {'name':name,'quality':{'v3':{'protocol':p,'two_channel_enabled':e},
    'tasks':[{'key':k,'level':1,'score':(0.8 if i%2 else 0.7) if first else .2} for i,k in enumerate(keys)]}}
 return {'models':[m('a',p1,e1,True),m('b',p2,e2,False)]}

@pytest.fixture(autouse=True)
def small_bootstrap(monkeypatch):
 monkeypatch.setattr(reporter,'BOOTSTRAP_REPS',40)
 monkeypatch.setattr(reporter,'MIN_BOOTSTRAP_TAIL',1)

@pytest.mark.parametrize('params,phrase',[
 (('legacy-single-channel',False,'two-channel-default',True),'różne'),
 (('two-channel-default',True,'two-channel-default',True),'zgodne'),
 (('nieznany',None,'two-channel-default',True),'nieznana'),
 (('two-channel-default',False,'two-channel-default',True),'sprzeczna'),
])
def test_uwaga_protokolu_w_json_i_markdown(params,phrase):
 d=doc(*params);before=copy.deepcopy(d);r=reporter.comparison_report(d)
 note=r['ostrzezenie_protokolu_porownania']
 assert phrase in note.lower() and 'nie dowod' in note.lower()
 assert note in reporter.comparison_markdown(d,precomputed=r)
 assert r['ogolem']['statistical_gate_passed'] is True
 assert r['ogolem']['publishable'] is False and d==before


def test_zgodne_podsumowania_nie_ukrywaja_sprzecznych_rekordow():
 d=doc();d['models'][0]['quality']['tasks'][0]['v3_enabled']=False
 r=reporter.comparison_report(d)
 assert 'w podsumowaniach' in r['ostrzezenie_protokolu_porownania']
 assert r['diagnostyka_protokolu']['a']['sprzeczne_z_deklaracja']==1
 assert 'sprzecznych deklaracji' in reporter.comparison_markdown(d,precomputed=r)


def test_stare_precomputed_ma_nieznana_diagnoze():
 r=reporter.comparison_report(doc());r.pop('ostrzezenie_protokolu_porownania',None)
 markdown=reporter.comparison_markdown({},precomputed=r)
 assert 'diagnoza deklaracji protokołów jest nieznana' in markdown.lower()
