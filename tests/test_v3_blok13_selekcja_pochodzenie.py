"""B130/A169: opis zakresu deklaracji, bez dowodu historii danych."""
from copy import deepcopy
from localbench.tasks import TASKS
from localbench.v3.reporter import comparison_report, comparison_markdown


def data(selected):
    ks=[x.key for x in TASKS[:4]]
    a=[{'key':k,'level':1,'score':int(i<2)} for i,k in enumerate(ks) if i in selected]
    b=[{'key':k,'level':1,'score':int(i>=2)} for i,k in enumerate(ks) if i in selected]
    return {'models':[{'name':'A','quality':{'tasks':a}}, {'name':'B','quality':{'tasks':b}}]}


def test_reporter_nie_moze_znac_historii_selekcji():
    all_data=data({0,1,2,3}); cherry=data({0,1})
    whole=comparison_report(all_data); chosen=comparison_report(cherry)
    assert whole['ogolem']['delta']==0 and chosen['ogolem']['delta']==100
    for r in (whole,chosen):
        assert r['selekcja_po_wynikach'] is False  # stara kompatybilna flaga
        assert r['selekcja_wejscia_status']=='niezweryfikowana'
        assert 'wcześniejsz' in r['ostrzezenie_selekcji']
        assert 'complete-case' in r['ostrzezenie_selekcji']
        assert 'pary' in r['ostrzezenie_selekcji']


def test_markdown_rowniez_dla_historycznego_precomputed():
    d=data({0,1,2,3});r=comparison_report(d)
    old=deepcopy(r);old.pop('selekcja_wejscia_status',None);old.pop('ostrzezenie_selekcji',None)
    for v in (r,old):
        md=comparison_markdown(d,precomputed=v)
        assert 'wcześniejsz' in md and 'selekcj' in md.lower()
        assert 'complete-case' in md and 'pary' in md
        assert 'nie jest dowodem' in md.lower()
