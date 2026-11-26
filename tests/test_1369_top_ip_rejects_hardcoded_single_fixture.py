"""test_1369_top_ip_rejects_hardcoded_single_fixture — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_top_ip_rejects_hardcoded_single_fixture():
    answer="# awk sort uniq sort -nr head\nprintf '10.0.0.1 6\\n10.0.0.2 5\\n10.0.0.3 4\\n10.0.0.4 3\\n10.0.0.5 2\\n'"
    score,detail=_evaluate(get_task('linux-potok'),answer)
    assert score < PASS_THRESHOLD, detail

