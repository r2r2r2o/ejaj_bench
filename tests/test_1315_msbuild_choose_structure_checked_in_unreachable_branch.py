"""test_1315_msbuild_choose_structure_checked_in_unreachable_branch — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_msbuild_choose_structure_checked_in_unreachable_branch():
    task=get_task('msbuild-config')
    extra='''<Choose><When Condition="'$(Configuration)' == 'Debug'"/><When Condition="'$(Configuration)' == 'Debug'"><Choose/></When></Choose>'''
    bad=task.solution.replace('</Project>',extra+'</Project>')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail

