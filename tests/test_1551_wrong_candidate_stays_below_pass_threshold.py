"""test_1551_wrong_candidate_stays_below_pass_threshold — wyodrębnione z tests/test_shard08_pwsh_guard_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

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
def test_wrong_candidate_stays_below_pass_threshold(key,old,new):
 t=get_task(key);assert old in t.solution
 assert _evaluate(t,t.solution.replace(old,new))[0] < PASS_THRESHOLD

