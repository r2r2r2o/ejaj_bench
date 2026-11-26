"""test_1396_async_order_explicitly_rejected_wrong_sequence_is_not_contradiction — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_async_order_explicitly_rejected_wrong_sequence_is_not_contradiction():
    answer='Nie D, C, B, A, lecz A, B, C, D: synchronicznie A i B, następnie mikrotask Promise, na końcu timer setTimeout.'
    score,detail=_evaluate(get_task('js-async-await'),answer)
    assert score==1,detail

