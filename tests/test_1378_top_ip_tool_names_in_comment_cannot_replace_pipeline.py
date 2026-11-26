"""test_1378_top_ip_tool_names_in_comment_cannot_replace_pipeline — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_top_ip_tool_names_in_comment_cannot_replace_pipeline():
    script = '''# awk sort uniq sort -nr head
python3 -c "from collections import Counter; c=Counter(line.split()[0] for line in open('access.log')); print(''.join(f'{ip} {n}\\n' for ip,n in c.most_common(5)),end='')"'''
    score,detail=_evaluate(get_task('linux-potok'),script)
    assert score < PASS_THRESHOLD, detail

