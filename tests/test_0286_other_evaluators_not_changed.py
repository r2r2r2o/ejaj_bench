"""test_0286_other_evaluators_not_changed — wyodrębnione z tests/test_audit_numeric_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_other_evaluators_not_changed():
 t=get_task('ds-hash-probing')
 assert t.evaluator.__module__ != 'localbench.tasks._internal.shard06_numeric'
 assert _evaluate(t,t.solution)[0]==1

