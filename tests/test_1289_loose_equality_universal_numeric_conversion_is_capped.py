"""test_1289_loose_equality_universal_numeric_conversion_is_capped — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_loose_equality_universal_numeric_conversion_is_capped():
    task=get_task('js-v-null-a-undefined')
    assert _evaluate(task,task.solution)[0]==1
    wrong="null i undefined: x == null. Dla pozostałych przypadków == sprowadza oba argumenty do liczby, np. '' == 0."
    assert _evaluate(task,wrong)[0]<1

