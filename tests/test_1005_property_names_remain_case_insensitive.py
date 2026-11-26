"""test_1005_property_names_remain_case_insensitive — wyodrębnione z tests/test_msbuild_structure_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_property_names_remain_case_insensitive():
 xml=get_task('msbuild-config').solution.replace('<Optimize>', '<optimize>').replace('</Optimize>','</optimize>')
 score,detail=_evaluate(get_task('msbuild-config'),xml)
 assert score==1,detail

