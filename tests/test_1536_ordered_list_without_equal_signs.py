"""test_1536_ordered_list_without_equal_signs — wyodrębnione z tests/test_shard08_powers_binding_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_ordered_list_without_equal_signs():
 t=get_task('wiedza-u-pierwiastek')
 answer='a) 3,2 x 10^7 sekund. b) 2 razy. c) 1024, 1 048 576, 1 073 741 824. d) 1024 jest około 1000, stąd KiB.'
 assert _evaluate(t,answer)[0]==1

