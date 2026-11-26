"""test_1302_msbuild_target_must_be_direct_child — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_msbuild_target_must_be_direct_child():
    task=get_task('msbuild-target')
    bad=task.solution.replace('<Project>','<Project><ItemGroup>').replace('</Project>','</ItemGroup></Project>')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

