"""Wiązanie potęg z wynikami i jawna alternatywa w częściach mowy."""
import itertools
from localbench.quality import _evaluate
from localbench.tasks import get_task


def test_every_permutation_of_power_values():
 t=get_task('wiedza-u-pierwiastek')
 for vals in itertools.permutations(('1024','1 048 576','1 073 741 824')):
  part=f'c) 2^10={vals[0]}, 2^20={vals[1]}, 2^30={vals[2]}.'
  answer='a) 3,2 x 10^7 sekund. b) 2 razy. '+part+' d) 1024 jest około 1000, stąd KiB.'
  assert (_evaluate(t,answer)[0]==1)==(vals==('1024','1 048 576','1 073 741 824')),answer


def test_ordered_list_without_equal_signs():
 t=get_task('wiedza-u-pierwiastek')
 answer='a) 3,2 x 10^7 sekund. b) 2 razy. c) 1024, 1 048 576, 1 073 741 824. d) 1024 jest około 1000, stąd KiB.'
 assert _evaluate(t,answer)[0]==1


def test_parts_of_speech_ambiguous_alternative_is_not_full():
 t=get_task('pl-czesci-mowy')
 assert _evaluate(t,'szybki: przymiotnik albo przysłówek, wczoraj: przysłówek, dwa: liczebnik')[0]<1


def test_negative_number_of_cells_not_full():
 t=get_task('wiedza-nauka')
 assert _evaluate(t,'1) K\n2) wat\n3) -10^13 komórek')[0]<1


def test_references():
 for key in ('wiedza-u-pierwiastek','pl-czesci-mowy','wiedza-nauka'):
  t=get_task(key);assert _evaluate(t,t.solution)[0]==1
