"""B146: audyt średniej ważonej, bez potwierdzenia prawidłowości poziomów."""
import copy,pytest
from localbench.scoring import summarize
from localbench.v3.self_grade_summary_audit import audit_self_grade_summary


def make():
 rows=[{'key':'a','domain':'fake','level':1,'score':0,'self_grade_pct':100},
       {'key':'b','domain':'fake','level':6,'score':0,'self_grade_pct':'0'}]
 return {'models':[{'name':'fake','quality':summarize(rows)}]}

def test_roznica_sredniej_wazonej_mimo_zgodnych_innych_pol():
 d=make();q=d['models'][0]['quality']
 assert q['self_grade_pct']==50 and q['self_grade_weighted_pct']==33.33
 q['self_grade_weighted_pct']=50
 r=audit_self_grade_summary(d);s=r['sygnaly']
 assert r['status']=='ostrzezenia' and not r['niepelne_dane']
 assert s['rozne_srednie_wazone']==1 and s['rozne_srednie']==0 and s['rozne_liczniki']==0


def test_stary_zapis_bez_wazonej_jest_niepelny():
 d=make();del d['models'][0]['quality']['self_grade_weighted_pct']
 r=audit_self_grade_summary(d)
 assert r['status']=='niepelne_dane' and r['sygnaly']['brak_sredniej_wazonej']==1

@pytest.mark.parametrize('value',[True,'33.33',float('inf'),-1,101,10**5000],
                         ids=['bool','tekst','inf','ujemna','powyzej','ogromna'])
def test_niepoprawna_wazona_deklaracja(value):
 d=make();d['models'][0]['quality']['self_grade_weighted_pct']=value
 r=audit_self_grade_summary(d)
 assert r['status']=='niepelne_dane' and r['sygnaly']['bledna_srednia_wazona']==1


def test_null_ze_wskazana_liczba_to_sprzecznosc():
 d=make();d['models'][0]['quality']['self_grade_weighted_pct']=None
 assert audit_self_grade_summary(d)['sygnaly']['rozne_srednie_wazone']==1


def test_bledny_poziom_nie_daje_wymyslonego_porownania():
 d=make();q=d['models'][0]['quality'];q['tasks'][0]['level']=float('inf')
 q['self_grade_weighted_pct']=5
 r=audit_self_grade_summary(d)
 assert r['status']=='niepelne_dane' and r['sygnaly']['nieobliczalna_srednia_wazona']==1
 assert r['sygnaly']['rozne_srednie_wazone']==0


def test_nieobiektowy_rekord_blokuje_porownanie():
 d=make();q=d['models'][0]['quality'];q['tasks'].append(None);q['self_grade_weighted_pct']=5
 r=audit_self_grade_summary(d)
 assert r['status']=='niepelne_dane' and r['sygnaly']['rozne_srednie_wazone']==0


def test_zerowy_licznik_i_none_srednia_wazona():
 d={'models':[{'quality':summarize([])}]};before=copy.deepcopy(d)
 r=audit_self_grade_summary(d)
 assert r['status']=='brak_wykrytych_ostrzezen' and d==before


def test_ostrzezenie_z_innego_modelu_i_niepelne_dane():
 d=make();d['models'][0]['quality']['self_grade_weighted_pct']=2
 m=make()['models'][0];del m['quality']['self_grade_weighted_pct'];d['models'].append(m)
 r=audit_self_grade_summary(d)
 assert r['status']=='ostrzezenia' and r['niepelne_dane']
 assert r['sygnaly']['rozne_srednie_wazone']==r['sygnaly']['brak_sredniej_wazonej']==1
