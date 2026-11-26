"""test_1419_safe_script_uses_argument_and_handles_missing_directory — wyodrębnione z tests/test_shard08_bash_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_safe_script_uses_argument_and_handles_missing_directory():
 t=get_task('bash-bezpieczny-skrypt')
 assert _evaluate(t,t.solution)[0]==1
 ignores_arg='''set -euo pipefail\nprintf 'PLIKI: 3\\n' > raport.txt'''
 assert _evaluate(t,ignores_arg)[0]<1
 wrong_count=t.solution.replace('((count+=1))','((count+=2))')
 assert _evaluate(t,wrong_count)[0]<1

