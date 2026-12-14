"""test_1453_576_event_date_assignments_and_orders — wyodrębnione z tests/test_shard08_domain_permutations_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import itertools

def test_576_event_date_assignments_and_orders():
 t=get_task('wiedza-h-daty-porzadek')
 events=('Druk','Konstantynopol','Kolumb','Rewolucja');years=(1440,1453,1492,1789)
 for assigned in itertools.permutations(years):
  for order in itertools.permutations(range(4)):
   text=', '.join(f'{events[i]} {assigned[i]} '+('XVIII' if assigned[i]==1789 else 'XV') for i in order)+'. Najbliższa para: druk i Konstantynopol, 13 lat.'
   score=_evaluate(t,text)[0]
   if assigned==years and order==(0,1,2,3):assert score==1,text
   else:assert score < PASS_THRESHOLD, text

