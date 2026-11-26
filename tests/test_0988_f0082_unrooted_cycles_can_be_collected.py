"""test_0988_f0082_unrooted_cycles_can_be_collected — wyodrębnione z tests/test_main_reference_runtime_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import gc
from localbench.tasks import get_task
import weakref

def test_f0082_unrooted_cycles_can_be_collected():
    class Node: pass
    a=Node();b=Node();a.other=b;b.other=a
    wa,wb=weakref.ref(a),weakref.ref(b)
    del a,b;gc.collect()
    assert wa() is None and wb() is None
    assert 'nieosiągalny cykl' in get_task('wzorce-v-obserwator-ktory-nie-odsubskrybowuje').solution

