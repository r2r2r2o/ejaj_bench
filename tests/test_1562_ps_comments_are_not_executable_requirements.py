"""test_1562_ps_comments_are_not_executable_requirements — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_ps_comments_are_not_executable_requirements():
 t=get_task('pwsh-procesy')
 answer='Get-Process | Sort-Object WS -Descending | Select-Object Name; # -First 5 / 1MB'
 assert _evaluate(t,answer)[0]<1

