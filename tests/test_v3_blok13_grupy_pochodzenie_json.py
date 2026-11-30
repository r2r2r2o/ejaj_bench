"""B140: pochodzenie grup w JSON jest jawne, bez zmiany liczb/bramek."""
from types import SimpleNamespace
import localbench.v3.reporter as module


def doc(n=3):
 return {'models':[{'name':name,'quality':{'tasks':[{'key':f'fikcyjny-{i}','level':1,'score':(i%2 if name=='A' else 0)} for i in range(n)]}} for name in ('A','B')]}


def test_ostrzezenie_w_agregacie_przy_znanym_kluczu(monkeypatch):
 monkeypatch.setattr(module,'get_task',lambda key:SimpleNamespace(domain='matematyka'))
 out=module.ComparisonReporter().aggregate(doc())
 assert out['dostepne'] and out['pary_nieznana_grupa']==0
 assert 'bieżąc' in out['ostrzezenie_pochodzenia_grup'].lower()
 assert 'historycz' in out['ostrzezenie_pochodzenia_grup'].lower()


def test_ostrzezenie_takze_przy_nieznanym_kluczu(monkeypatch):
 monkeypatch.setattr(module,'get_task',lambda key:None)
 out=module.ComparisonReporter().aggregate(doc())
 assert out['pary_nieznana_grupa']==3 and out['ostrzezenie_pochodzenia_grup']


def test_stare_precomputed_nadal_ma_notke_w_markdown(monkeypatch):
 monkeypatch.setattr(module,'get_task',lambda key:SimpleNamespace(domain='polski'))
 raw=module.ComparisonReporter().aggregate(doc());raw.pop('ostrzezenie_pochodzenia_grup')
 md=module.comparison_markdown(doc(),precomputed=raw)
 assert 'Pochodzenie grup:' in md and 'bieżącego rejestru' in md
