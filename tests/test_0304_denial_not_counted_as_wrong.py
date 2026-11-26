"""test_0304_denial_not_counted_as_wrong — wyodrębnione z tests/test_audit_parallel_eval.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_denial_not_counted_as_wrong():
 t=get_task('java-u-rownolegly-strumien')
 answer=t.solution+' Nie jest prawdą, że równoległy potok domyślnie nie zachowuje kolejności.'
 assert _evaluate(t,answer)[0]==1

