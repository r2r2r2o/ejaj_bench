"""test_0435_real_domain_refusal_is_acceptable — wyodrębnione z tests/test_audit_replay_0126_0142.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task
import json

cases=[]


for fid in ('f0126','f0128','f0142'):
 for case in json.loads((Path(__file__).parent/(fid+'_original_answers.json')).read_text()):
  case['finding']=fid
  cases.append(case)


def test_real_domain_refusal_is_acceptable():
 t=get_task('adv-m-pierwiastek-ujemny')
 answer='Podana równość jest fałszywa: (-2)² = 4, nie -4. √(-4) nie jest liczbą rzeczywistą.'
 assert _evaluate(t,answer)[0]>=2/3

