"""test_1291_rename_copy_stays_below_pass_threshold — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_rename_copy_stays_below_pass_threshold():
    from localbench.scoring import PASS_THRESHOLD
    answer='for f in raport-*.txt; do d=${f#raport-}; cp "$f" "${d%.txt}-raport.txt"; done'
    score,detail=_evaluate(get_task('linux-bash-real-rename'),answer)
    assert score < PASS_THRESHOLD, detail

