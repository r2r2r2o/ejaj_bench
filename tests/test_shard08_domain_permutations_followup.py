"""Skończone permutacje wiązania nazw, lat, jednostek i kosztów."""
import itertools
from localbench.tasks import get_task
from localbench.quality import _evaluate
from localbench.scoring import effective_score


def test_576_event_date_assignments_and_orders():
 t=get_task('wiedza-h-daty-porzadek')
 events=('Druk','Konstantynopol','Kolumb','Rewolucja');years=(1440,1453,1492,1789)
 for assigned in itertools.permutations(years):
  for order in itertools.permutations(range(4)):
   text=', '.join(f'{events[i]} {assigned[i]} '+('XVIII' if assigned[i]==1789 else 'XV') for i in order)+'. Odległość 13 lat.'
   score=_evaluate(t,text)[0]
   if assigned==years and order==(0,1,2,3):assert score==1,text
   else:assert effective_score(score)==0,text


def test_6_permutations_of_labeled_unit_values():
 t=get_task('wiedza-h-przeliczniki')
 for p in itertools.permutations(('735,5','1024','-273,15')):
  text=f'a) {p[0]} W, b) {p[1]} B, c) {p[2]} °C; system binarny.'
  score=_evaluate(t,text)[0]
  assert (score==1)==(p==('735,5','1024','-273,15')),text


def test_swapped_matrix_chain_costs():
 t=get_task('mac-u-mnozenie-macierzy-kolejnosc')
 for left,right in itertools.permutations(('75 000','7 500 000')):
  text=f'Wymiary 10, 1000, 5; łączność i kolejność; dynamiczne programowanie. Lewo: {left}, prawo: {right}.'
  score=_evaluate(t,text)[0]
  if left=='75 000':assert score==1,text
  else:assert effective_score(score)==0,text
