"""test_1523_fixed_output_cannot_pass — wyodrębnione z tests/test_shard08_logs_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_fixed_output_cannot_pass():
 t=get_task('bash-logi-bledow')
 bad="printf 'a b.log: 3\\napp.log: 1\\nzero.log: 0\\nTOTAL: 4\\n'"
 assert _evaluate(t,bad)[0]<1

