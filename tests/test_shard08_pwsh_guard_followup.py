"""Celowane statyczne guardy; brak ogólnej gwarancji wykonania."""
import pytest
from localbench.quality import _evaluate
from localbench.scoring import effective_score
from localbench.tasks import get_task

@pytest.mark.parametrize('key,old,new',[
 ('pwsh-procesy','-Descending','-Descending:$false'),
 ('pwsh-procesy','/ 1MB','* 1MB'),
 ('pwsh-procesy','Select-Object -First 5','Select-Object -First 5 Name | Select-Object -First 5'),
 ('pwsh-pliki','-lt','-gt'),
 ('pwsh-pliki','-Force',''),
 ('pwsh-pliki','-Force','-Force:$false'),
 ('pwsh-pliki','C:\\logs','C:\\other'),
 ('pwsh-erroraction','exit 1','exit 10'),
 ('pwsh-erroraction','exit 1','if ($false) { exit 1 }'),
])
def test_wrong_candidate_is_below_effective_threshold(key,old,new):
 t=get_task(key);assert old in t.solution
 assert effective_score(_evaluate(t,t.solution.replace(old,new))[0])==0

@pytest.mark.parametrize('key',['pwsh-procesy','pwsh-pliki','pwsh-erroraction'])
def test_references(key):
 t=get_task(key);assert _evaluate(t,t.solution)[0]==1
