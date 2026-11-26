"""test_1565_rounding_alias_and_list_removal_contradiction — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_rounding_alias_and_list_removal_contradiction():
 t=get_task('wiedza-u-pierwiastek')
 wrong=t.solution.replace('3,2 × 10^7','3,1 × 10^7')
 assert _evaluate(t,wrong)[0] < PASS_THRESHOLD
 t=get_task('prog-h-usuwanie-z-listy-w-petli')
 wrong='Lista [2, 4, 6] daje pustą listę, [2, 4, 5] daje [4, 5]. Iterator zachowuje indeks, element przesuwa się po remove, zostaje pominięty. Poprawka to nowa lista: return [x for x in xs if x % 2 != 0].'
 assert _evaluate(t,wrong)[0] < PASS_THRESHOLD

