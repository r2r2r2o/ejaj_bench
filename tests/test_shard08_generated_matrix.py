"""Skończony oracle permutacyjny macierzy i etykiet shardu 08."""
import itertools
from localbench.quality import _evaluate
from localbench.tasks import get_task


def test_all_four_value_permutations_are_bound_to_2x2_positions():
 task=get_task('mat-mnozenie')
 for p in itertools.permutations((19,22,43,50)):
  s=f'A·B = [[{p[0]},{p[1]}],[{p[2]},{p[3]}]]'
  assert (_evaluate(task,s)[0]==1)==(p==(19,22,43,50)),s


def test_double_matrix_swap_cross_product():
 task=get_task('mat-mnozenie-nieprzemienne')
 ab,ba=[[2,1],[4,3]],[[3,4],[1,2]]
 other=[[[2,4],[1,3]],[[1,2],[3,4]],[[2,1,4,3]],[[2,1],[4,3],[9,9]]]
 for a,b in itertools.product([ab,ba]+other,repeat=2):
  s=f'A·B = {a}\nB·A = {b}'
  assert (_evaluate(task,s)[0]==1)==(a==ab and b==ba),s


def test_correct_intermediate_calculation_is_not_literal_result():
 task=get_task('mat-mnozenie')
 assert _evaluate(task,'A·B = [[1*5+2*7,1*6+2*8],[3*5+4*7,3*6+4*8]] = [[19,22],[43,50]]')[0]==1
 assert _evaluate(task,'A·B = [[19,22],[43,50]] = [[19,22],[50,43]]')[0]==0
 assert _evaluate(task,'A·B = [[19,22],[43,50]]; A·B = [[19,22],[50,43]]')[0]==0


def test_all_polish_case_label_permutations():
 task=get_task('pl-gramatyka-przypadki')
 labels=('M','D','C','B','N','Ms','W');answers=('kot','kota','kotu','kota','kotem','kocie','kocie')
 # Repeated answers are mathematically indistinguishable; exact tuples decide oracle.
 for p in set(itertools.permutations(answers)):
  s=', '.join(f'{k}: {v}' for k,v in zip(labels,p))
  assert (_evaluate(task,s)[0]==1)==(p==answers),s


def test_planet_order_all_pair_swaps_and_rogue_extra():
 task=get_task('basic-planety')
 a=['Merkury','Wenus','Ziemia','Mars','Jowisz','Saturn','Uran','Neptun']
 assert _evaluate(task,'Planety: '+', '.join(a))[0]==1
 for i,j in itertools.combinations(range(8),2):
  b=a.copy();b[i],b[j]=b[j],b[i];assert _evaluate(task,'Planety: '+', '.join(b))[0]==0
 for x in ('Pluton','Nieznany','planeta X'):
  assert _evaluate(task,'Planety: '+', '.join(a+[x]))[0]==0
