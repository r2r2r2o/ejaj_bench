"""test_1572_reference_and_prompt_specify_fixed_configuration — wyodrębnione z tests/test_shard08_retry_binding_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reference_and_prompt_specify_fixed_configuration():
 t=get_task('gh-znajdz-mechanizm-retry')
 assert 'Retry(total=3)' in t.prompt
 assert _evaluate(t,t.solution)[0]==1

