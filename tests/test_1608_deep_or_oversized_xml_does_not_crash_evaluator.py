"""test_1608_deep_or_oversized_xml_does_not_crash_evaluator — wyodrębnione z tests/test_shard08_xml_physics_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_deep_or_oversized_xml_does_not_crash_evaluator():
 t=get_task('xml-u-rekonstrukcja-dokumentu')
 for xml in ('<a>'+'<b>'*1500+'</b>'*1500+'</a>', '<a>'+('<b/>'*13000)+'</a>'):
  score,_=_evaluate(t,xml)
  assert score<1

