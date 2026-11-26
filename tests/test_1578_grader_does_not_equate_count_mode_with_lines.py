"""test_1578_grader_does_not_equate_count_mode_with_lines — wyodrębnione z tests/test_shard08_rg_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
import pytest
import shutil

RG=shutil.which('rg') or '/home/user/.cache/ripgrep/pkg/usr/bin/rg'


pytestmark=pytest.mark.skipif(not Path(RG).is_file(),reason='brak lokalnego ripgrep')


def test_grader_does_not_equate_count_mode_with_lines():
 if not any(Path(p).is_file() for p in ('/usr/local/bin/rg','/usr/bin/rg','/bin/rg')):
  pytest.skip('brak ripgrep w PATH izolowanego workera')
 from localbench.quality import _evaluate
 from localbench.tasks import get_task
 t=get_task('cli-grep-ripgrep')
 assert _evaluate(t,t.solution)[0]==1
 wrong="rg -n --count-matches -g '*.py' -g '!**/venv/**' -e 'TODO:|FIXME:' src/"
 assert _evaluate(t,wrong)[0]<1

