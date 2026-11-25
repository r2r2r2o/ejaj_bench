import json
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

cases=json.loads((Path(__file__).parent/'f0019_f0112_f0114_f0136.json').read_text())

def test_percentage_point_binding():
 t=get_task('mat-procent-punkty')
 assert _evaluate(t,cases['F0019']['correct-format'])[0]==1
 assert _evaluate(t,cases['F0019']['wrong-pp'])[0]<2/3
 assert _evaluate(t,'p.p.: 1, procent: 20% (nie 25%)')[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

@pytest.mark.parametrize('finding,key',[
 ('F0112','anom-h-okno-uszrednia-skok'),
 ('F0114','anomalie-v-zmiana-poziomu'),
 ('F0136','dane-pulapka-simpson'),
])
def test_old_reference_and_current_reference(finding,key):
 t=get_task(key)
 assert _evaluate(t,cases[finding])[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_simpson_denial_not_flagged():
 t=get_task('dane-pulapka-simpson')
 assert _evaluate(t,t.solution+' Nie jest prawdą, że to paradoks Simpsona.')[0]==1
