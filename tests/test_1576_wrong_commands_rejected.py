"""test_1576_wrong_commands_rejected — wyodrębnione z tests/test_shard08_rg_exec_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path

HAS_RG=any(Path(p).is_file() for p in ('/usr/local/bin/rg','/usr/bin/rg','/bin/rg'))


@pytest.mark.skipif(not HAS_RG,reason='rg niedostępne w PATH workera')
@pytest.mark.parametrize('old,new',[
 ('--count-matches','--count'),
 ("-g '!**/venv/**'", "-g '**/venv/**'"),
])
def test_wrong_commands_rejected(old,new):
 t=get_task('cli-grep-ripgrep');bad=t.solution.replace(old,new)
 assert _evaluate(t,bad)[0] < PASS_THRESHOLD

