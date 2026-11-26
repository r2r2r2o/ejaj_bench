"""test_1539_references — wyodrębnione z tests/test_shard08_powers_binding_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_references():
 for key in ('wiedza-u-pierwiastek','pl-czesci-mowy','wiedza-nauka'):
  t=get_task(key);assert _evaluate(t,t.solution)[0]==1

