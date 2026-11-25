"""Ukryte pliki są plikami .log; ich pominięcie nie spełnia zadania."""
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

@pytest.mark.parametrize('key',['bash-logi-bledow','bash-bezpieczny-skrypt'])
def test_reference_handles_hidden_logs(key):
 t=get_task(key);assert _evaluate(t,t.solution)[0]==1

@pytest.mark.parametrize('key',['bash-logi-bledow','bash-bezpieczny-skrypt'])
def test_glob_without_dotglob_is_not_full(key):
 t=get_task(key);bad=t.solution.replace('nullglob dotglob','nullglob')
 assert _evaluate(t,bad)[0]<1
