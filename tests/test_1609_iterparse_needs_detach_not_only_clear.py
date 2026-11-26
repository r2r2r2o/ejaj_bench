"""test_1609_iterparse_needs_detach_not_only_clear — wyodrębnione z tests/test_shard08_xml_physics_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_iterparse_needs_detach_not_only_clear():
 t=get_task('xml-u-streaming-bardzo-duzy')
 bad='Użyj iterparse strumieniowo, agregat przyrostowo; nie wczytuj całego drzewa. Bierz przestrzenie nazw i kodowanie. Po rekordzie wywołaj elem.clear().'
 assert _evaluate(t,bad)[0]<1

