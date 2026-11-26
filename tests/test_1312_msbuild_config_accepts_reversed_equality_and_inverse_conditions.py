"""test_1312_msbuild_config_accepts_reversed_equality_and_inverse_conditions — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_msbuild_config_accepts_reversed_equality_and_inverse_conditions():
    task=get_task('msbuild-config')
    reverse=task.solution.replace("'$(Configuration)' == 'Debug'", "'Debug' == '$(Configuration)'").replace("'$(Configuration)' == 'Release'", "'Release' == '$(Configuration)'")
    inverse=task.solution.replace("'$(Configuration)' == 'Debug'", "'$(Configuration)' != 'Release'").replace("'$(Configuration)' == 'Release'", "'$(Configuration)' != 'Debug'")
    for answer in (reverse,inverse):
        score,detail=_evaluate(task,answer)
        assert score==1,detail

