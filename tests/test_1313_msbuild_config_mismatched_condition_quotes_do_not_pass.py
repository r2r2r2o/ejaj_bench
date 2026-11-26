"""test_1313_msbuild_config_mismatched_condition_quotes_do_not_pass — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_msbuild_config_mismatched_condition_quotes_do_not_pass():
    task=get_task('msbuild-config')
    bad=task.solution.replace("'$(Configuration)' == 'Debug'", "'$(Configuration)&quot; == 'Debug'")
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail

