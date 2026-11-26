"""test_1007_target_message_task_name_can_be_lowercase — wyodrębnione z tests/test_msbuild_structure_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_target_message_task_name_can_be_lowercase():
 xml=get_task('msbuild-target').solution.replace('<Message','<message')
 score,detail=_evaluate(get_task('msbuild-target'),xml)
 assert score==1,detail

