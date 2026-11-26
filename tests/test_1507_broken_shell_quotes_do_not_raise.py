"""test_1507_broken_shell_quotes_do_not_raise — wyodrębnione z tests/test_shard08_gh_pr_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

def evaluate(s):return _evaluate(get_task('gh-pr-analiza'),s)[0]


def test_broken_shell_quotes_do_not_raise():
 assert evaluate("```bash\ngh pr list 'unclosed\n```\nPodziel limit 1000.")<1

