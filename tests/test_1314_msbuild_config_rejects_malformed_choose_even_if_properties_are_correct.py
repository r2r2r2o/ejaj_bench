"""test_1314_msbuild_config_rejects_malformed_choose_even_if_properties_are_correct — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('invalid',[
 '<Choose/>',
 '<Choose><Otherwise/></Choose>',
 '<Choose><Otherwise/><Otherwise/></Choose>',
 '<Choose><Otherwise/><When Condition="\'$(Configuration)\' == \'Debug\'"/></Choose>',
 '<Choose><When Condition="\'$(Configuration)\' == \'Debug\'"/><Otherwise Condition="\'x\'==\'x\'"/></Choose>',
])
def test_msbuild_config_rejects_malformed_choose_even_if_properties_are_correct(invalid):
    task=get_task('msbuild-config')
    bad=task.solution.replace('</Project>',invalid+'</Project>')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail

