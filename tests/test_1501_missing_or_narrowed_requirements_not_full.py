"""test_1501_missing_or_narrowed_requirements_not_full — wyodrębnione z tests/test_shard08_gh_pr_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task
import pytest
from localbench.quality import _evaluate

def evaluate(s):return _evaluate(get_task('gh-pr-analiza'),s)[0]


@pytest.mark.parametrize('old,new',[
 ('--state all','--state merged'),
 ('django/django','foo/bar'),('--label async','--label bug'),
 ('2025-01-01..2025-12-31','2024-01-01..2024-12-31'),
 ('2025-01-01..2025-12-31','2025-01-01..2025-06-30'),
 ('12345','42'),('number,title','number'),('--limit 1000','--limit 30'),
 ('closed:2025-01-01..2025-12-31','closed:2025-01-01..2025-12-31 author:alice'),
 (".files[].path",".files[0].path"),
 ('--json number,title','--json number,title --json number'),
 ("--limit 1000 --json", "--limit 1000 --author someone --json"),
 ("--jq '.files[].path'", "--jq '.files[].path' | head -n 1"),
])
def test_missing_or_narrowed_requirements_not_full(old,new):
 t=get_task('gh-pr-analiza'); text=t.solution.replace(old,new)
 assert evaluate(text) < PASS_THRESHOLD

