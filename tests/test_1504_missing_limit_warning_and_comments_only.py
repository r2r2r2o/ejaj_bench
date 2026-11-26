"""test_1504_missing_limit_warning_and_comments_only — wyodrębnione z tests/test_shard08_gh_pr_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task
from localbench.quality import _evaluate

def evaluate(s):return _evaluate(get_task('gh-pr-analiza'),s)[0]


def test_missing_limit_warning_and_comments_only():
 t=get_task('gh-pr-analiza'); cmds=t.solution.split('```')[1]
 assert evaluate('```'+cmds+'```') < PASS_THRESHOLD
 comments='```bash\n'+'\n'.join('# '+line for line in cmds.splitlines())+'\n```\nPodziel zakresy ze względu na limit 1000.'
 assert evaluate(comments) < PASS_THRESHOLD

