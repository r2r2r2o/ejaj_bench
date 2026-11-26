"""test_1534_distinct_lock_senses — wyodrębnione z tests/test_shard08_polish_units.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_distinct_lock_senses():
 assert _evaluate(get_task('pl-homonimy'),'zamek drzwi otwierany kluczem\nzamek w kurtce suwak\nzamek warowna budowla')[0]==1
 assert _evaluate(get_task('pl-homonimy'),'zamek w kurtce, suwak w spodniach, błyskawiczny zamek odzieży')[0]<1

