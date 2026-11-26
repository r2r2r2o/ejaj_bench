"""test_1429_reference_and_bad_check_after_for — wyodrębnione z tests/test_shard08_cmd_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reference_and_bad_check_after_for():
 task=get_task('cmd-zmienne')
 assert _evaluate(task,task.solution)[0]==1
 old='''setlocal
for /f "delims=" %%i in ('dir /b') do set "PLIKI=%%i"
if %errorlevel% neq 0 exit /b 1
exit /b 0'''
 assert _evaluate(task,old)[0]<1

