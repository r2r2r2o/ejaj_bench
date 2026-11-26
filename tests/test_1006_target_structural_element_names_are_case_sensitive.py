"""test_1006_target_structural_element_names_are_case_sensitive — wyodrębnione z tests/test_msbuild_structure_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('mutate',[
 lambda s:s.replace('<Project', '<project').replace('</Project>','</project>'),
 lambda s:s.replace('<Target','<target').replace('</Target>','</target>'),
])
def test_target_structural_element_names_are_case_sensitive(mutate):
 xml=mutate(get_task('msbuild-target').solution)
 score,detail=_evaluate(get_task('msbuild-target'),xml)
 assert score < PASS_THRESHOLD, detail

