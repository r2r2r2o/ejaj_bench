"""test_1575_reference_and_dead_commands — wyodrębnione z tests/test_shard08_rg_exec_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path

HAS_RG=any(Path(p).is_file() for p in ('/usr/local/bin/rg','/usr/bin/rg','/bin/rg'))


@pytest.mark.skipif(not HAS_RG,reason='rg niedostępne w PATH workera')
def test_reference_and_dead_commands():
 t=get_task('cli-grep-ripgrep');assert _evaluate(t,t.solution)[0]==1
 bad='if false; then\n'+t.solution+'\nfi'
 assert _evaluate(t,bad)[0] < PASS_THRESHOLD
 assert _evaluate(t,t.solution.replace('\n','; '))[0]==1

