"""test_1426_water_alternative_excluded_inside_parenthetical — wyodrębnione z tests/test_shard08_binding_second_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_water_alternative_excluded_inside_parenthetical():
 t=get_task('basic-pierwiastek-h2o')
 assert _evaluate(t,'Wzór: H2O (nie H2O2), Masa: 18 u')[0]==1

