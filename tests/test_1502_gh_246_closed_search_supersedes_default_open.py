"""test_1502_gh_246_closed_search_supersedes_default_open — wyodrębnione z tests/test_shard08_gh_pr_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import pytest
from localbench.quality import _evaluate

def evaluate(s):return _evaluate(get_task('gh-pr-analiza'),s)[0]


@pytest.mark.parametrize('state',['--state open',''])
def test_gh_246_closed_search_supersedes_default_open(state):
 t=get_task('gh-pr-analiza')
 assert evaluate(t.solution.replace('--state all',state))==1

