"""test_1499_reference — wyodrębnione z tests/test_shard08_gh_pr_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

def evaluate(s):return _evaluate(get_task('gh-pr-analiza'),s)[0]


def test_reference():
 t=get_task('gh-pr-analiza')
 assert evaluate(t.solution)==1
 assert '1000' in t.prompt

