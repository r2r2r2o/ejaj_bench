"""test_1490_no_branch_instruction_is_rejected — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_no_branch_instruction_is_rejected():
 t=get_task('gh-znajdz-konfiguracje');assert _evaluate(t,t.solution.split('```',2)[0]+'```'+t.solution.split('```',2)[1]+'```')[0]==0

