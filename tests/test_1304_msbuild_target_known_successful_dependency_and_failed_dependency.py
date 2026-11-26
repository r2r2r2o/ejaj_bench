"""test_1304_msbuild_target_known_successful_dependency_and_failed_dependency — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_msbuild_target_known_successful_dependency_and_failed_dependency():
    task=get_task('msbuild-target')
    core=task.solution.replace('AfterTargets="Build"', 'AfterTargets="Build" DependsOnTargets="Prep"')
    good=core.replace('</Project>','<Target Name="Prep"><Message Text="OK" /></Target></Project>')
    bad=core.replace('</Project>','<Target Name="Prep"><Error Text="fatal" /></Target></Project>')
    score,detail=_evaluate(task,good)
    assert score==1,detail
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail

