"""test_0303_original_old_and_current_reference — wyodrębnione z tests/test_audit_parallel_eval.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from fixture_paths import FIXTURES
import json

old=json.loads((FIXTURES/'f0116_original_answer.json').read_text())


def test_original_old_and_current_reference():
 t=get_task('java-u-rownolegly-strumien')
 assert _evaluate(t,old)[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

