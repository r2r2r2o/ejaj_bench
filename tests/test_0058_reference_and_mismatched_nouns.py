"""test_0058_reference_and_mismatched_nouns — wyodrębnione z tests/test_audit_en_much_many.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reference_and_mismatched_nouns():
 task=get_task('en-v-much-many')
 assert _evaluate(task,task.solution)[0]==1
 assert _evaluate(task,task.prompt)[0]<.5
 bad='I have many time and much friends, so I only made several calls but spent a lot of money. Time and money are uncountable; friends and calls are countable.'
 assert _evaluate(task,bad)[0]==0

