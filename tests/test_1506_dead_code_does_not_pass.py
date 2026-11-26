"""test_1506_dead_code_does_not_pass — wyodrębnione z tests/test_shard08_gh_pr_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task
from localbench.quality import _evaluate

def evaluate(s):return _evaluate(get_task('gh-pr-analiza'),s)[0]


def test_dead_code_does_not_pass():
 t=get_task('gh-pr-analiza');text=t.solution.replace('```bash\n','```bash\nif false; then\n').replace('\n```','\nfi\n```',1)
 assert evaluate(text) < PASS_THRESHOLD

