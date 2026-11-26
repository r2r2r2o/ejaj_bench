"""test_1008_target_rejects_invalid_project_or_target_attributes — wyodrębnione z tests/test_msbuild_structure_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('mutate',[
 lambda s:s.replace('</Project>','<Bogus/></Project>'),
 lambda s:s.replace('Name="WypiszInfo"','Name="WypiszInfo" Bogus="1"'),
])
def test_target_rejects_invalid_project_or_target_attributes(mutate):
 xml=mutate(get_task('msbuild-target').solution)
 score,detail=_evaluate(get_task('msbuild-target'),xml)
 assert score < PASS_THRESHOLD, detail

