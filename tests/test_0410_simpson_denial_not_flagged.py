"""test_0410_simpson_denial_not_flagged — wyodrębnione z tests/test_audit_replay_0019_0136.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_simpson_denial_not_flagged():
 t=get_task('dane-pulapka-simpson')
 assert _evaluate(t,t.solution+' Nie jest prawdą, że to paradoks Simpsona.')[0]==1

