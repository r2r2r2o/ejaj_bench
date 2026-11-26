"""test_1427_concrete_false_positive — wyodrębnione z tests/test_shard08_cmd_binding_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('old,new',[
 ('if errorlevel 1 goto :failure','ver >nul\nif errorlevel 1 goto :failure'),
 ('in ("%LISTFILE%")','in ("%OTHER%")'),
 ('dir /b "%~1"','dir /b "%~2"'),
 ('echo PLIKI=!PLIKI!','set "PLIKI="\necho PLIKI=!PLIKI!'),
])
def test_concrete_false_positive(old,new):
 t=get_task('cmd-zmienne');assert old in t.solution
 assert _evaluate(t,t.solution.replace(old,new))[0] < PASS_THRESHOLD

