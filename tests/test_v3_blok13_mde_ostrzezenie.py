"""B156: ostrożne objaśnienie MDE, bez zmiany bramki lub obliczeń."""
import copy
import pytest
from localbench.v3 import reporter
from localbench.tasks import TASKS

@pytest.fixture(autouse=True)
def limited_bootstrap(monkeypatch):
 monkeypatch.setattr(reporter,'BOOTSTRAP_REPS',40)
 monkeypatch.setattr(reporter,'MIN_BOOTSTRAP_TAIL',1)

def data():
 keys=[t.key for t in TASKS[:8]]
 return {'models':[{'name':name,'quality':{'tasks':[{'key':k,'level':1,'score':score} for k in keys]}}
                   for name,score in [('fake-a',.5),('fake-b',.5)]]}

def test_zero_mde_nie_jest_gwarancja():
 d=data();before=copy.deepcopy(d);r=reporter.comparison_report(d)
 assert r['ogolem']['mde_pp']==0 and r['ogolem']['publishable'] is False
 note=r['ostrzezenie_mde']
 assert 'nie gwarantuje' in note.lower() and 'zer' in note.lower()
 md=reporter.comparison_markdown(d,precomputed=r)
 assert note in md and '**Ograniczenie MDE:**' in md and d==before

def test_stare_precomputed_tez_ma_uwage():
 r=reporter.comparison_report(data());r.pop('ostrzezenie_mde')
 md=reporter.comparison_markdown({},precomputed=r)
 assert reporter.MDE_OSTRZEZENIE in md

def test_niedostepne_porownanie_ma_uwage_json():
 r=reporter.comparison_report({'models':[]})
 assert not r['dostepne'] and r['ostrzezenie_mde']==reporter.MDE_OSTRZEZENIE
