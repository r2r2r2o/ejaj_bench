"""test_1503_alias_and_explicit_public_host — wyodrębnione z tests/test_shard08_gh_pr_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

def evaluate(s):return _evaluate(get_task('gh-pr-analiza'),s)[0]


def test_alias_and_explicit_public_host():
 t=get_task('gh-pr-analiza')
 s=t.solution.replace('gh pr list','gh pr ls').replace('django/django','github.com/django/django')
 assert evaluate(s)==1

