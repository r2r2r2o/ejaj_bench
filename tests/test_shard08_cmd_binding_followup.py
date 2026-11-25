"""Kontrprzykłady F0355; statyka nie jest równoważna wykonaniu CMD."""
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate
from localbench.scoring import effective_score

@pytest.mark.parametrize('old,new',[
 ('if errorlevel 1 goto :failure','ver >nul\nif errorlevel 1 goto :failure'),
 ('in ("%LISTFILE%")','in ("%OTHER%")'),
 ('dir /b "%~1"','dir /b "%~2"'),
 ('echo PLIKI=!PLIKI!','set "PLIKI="\necho PLIKI=!PLIKI!'),
])
def test_concrete_false_positive(old,new):
 t=get_task('cmd-zmienne');assert old in t.solution
 assert effective_score(_evaluate(t,t.solution.replace(old,new))[0])==0


def test_reference():
 t=get_task('cmd-zmienne');assert _evaluate(t,t.solution)[0]==1
