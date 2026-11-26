"""test_1535_every_permutation_of_power_values — wyodrębnione z tests/test_shard08_powers_binding_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import itertools

def test_every_permutation_of_power_values():
 t=get_task('wiedza-u-pierwiastek')
 for vals in itertools.permutations(('1024','1 048 576','1 073 741 824')):
  part=f'c) 2^10={vals[0]}, 2^20={vals[1]}, 2^30={vals[2]}.'
  answer='a) 3,2 x 10^7 sekund. b) 2 razy. '+part+' d) 1024 jest około 1000, stąd KiB.'
  assert (_evaluate(t,answer)[0]==1)==(vals==('1024','1 048 576','1 073 741 824')),answer

