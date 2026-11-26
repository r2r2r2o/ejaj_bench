"""test_1303_msbuild_target_unknown_dependency_not_counted — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_msbuild_target_unknown_dependency_not_counted():
    task=get_task('msbuild-target')
    bad=task.solution.replace('AfterTargets="Build"', 'AfterTargets="Build" DependsOnTargets="NoSuchTarget"')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail

