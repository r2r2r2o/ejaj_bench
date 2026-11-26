"""test_1011_true_condition_on_error_is_still_unconditional — wyodrębnione z tests/test_msbuild_true_condition.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('where',['target','dependency'])
def test_true_condition_on_error_is_still_unconditional(where):
    xml=get_task('msbuild-target').solution
    if where=='target':
        xml=xml.replace('<Message ','<Error Condition="true" Text="fatal"/><Message ')
    else:
        xml=xml.replace('AfterTargets="Build"','AfterTargets="Build" DependsOnTargets="Prep"')
        xml=xml.replace('</Project>','<Target Name="Prep"><Error Condition="true" Text="fatal"/></Target></Project>')
    score,detail=_evaluate(get_task('msbuild-target'),xml)
    assert score < PASS_THRESHOLD, detail

