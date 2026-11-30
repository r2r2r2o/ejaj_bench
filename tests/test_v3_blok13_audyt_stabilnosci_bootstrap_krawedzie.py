"""B157: granularny kontrakt par i niejednoznacznej zgodności seedów."""
import copy
from localbench.v3.bootstrap_stability_audit import audit_bootstrap_stability


def results():
 a=[{'key':'secret-1','score':.5,'level':1},
    {'key':'secret-2','score':.5,'level':3},
    {'key':'secret-3','score':.5,'level':2},
    {'key':'secret-4','score':.5,'level':1}]
 b=copy.deepcopy(a)
 return {'models':[{'name':'a','quality':{'tasks':a}}, {'name':'b','quality':{'tasks':b}}]}


def test_stale_roznice_nie_swiadcza_o_waznosci_ci():
 d=results();r=audit_bootstrap_stability(d,'a','b',n_seeds=2,reps=100)
 assert r['status']=='ograniczony' and r['dopuszczone']==0 and r['niedopuszczone']==2
 assert r['zakres_dolnych_ci']==[0,0] and r['zakres_gornych_ci']==[0,0]
 assert 'nie gwarantuje' in r['uwaga'].lower()


def test_diagnostyka_duplikatow_bledow_i_poziomow():
 d=results();a,b=[m['quality']['tasks'] for m in d['models']]
 a.append(copy.deepcopy(a[0]))
 b[1]['error']=True
 b[2]['level']=6
 r=audit_bootstrap_stability(d,'a','b',n_seeds=2,reps=100)
 assert r['status']=='niepelne_dane' and r['pary']==1
 assert r['duplikaty_klucze_a']==1 and r['bledy_b']==1 and r['rozne_poziomy']==1


def test_przestawienie_rekordow_nie_zmienia_audytu():
 d=results();r1=audit_bootstrap_stability(d,'a','b',n_seeds=3,reps=100)
 for m in d['models']:m['quality']['tasks'].reverse()
 assert r1==audit_bootstrap_stability(d,'a','b',n_seeds=3,reps=100)
