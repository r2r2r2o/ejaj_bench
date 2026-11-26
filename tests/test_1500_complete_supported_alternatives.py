"""test_1500_complete_supported_alternatives — wyodrębnione z tests/test_shard08_gh_pr_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

def evaluate(s):return _evaluate(get_task('gh-pr-analiza'),s)[0]


@pytest.mark.parametrize('commands',[
 "gh pr list --repo django/django --state closed --label async --search 'closed:2025-01-01..2025-12-31' --limit 1000\ngh pr diff 12345 --repo django/django --name-only",
 "gh pr list -Rdjango/django -sall -lasync -S'closed:2025-01-01..2025-12-31' -L1000 --json number,title\ngh pr view -Rdjango/django 12345 --json files",
 "gh pr list --repo=django/django --state=all --label=async --search='closed:2025-01-01..2025-12-31 is:pr' --limit=1000 --json=number,title\ngh pr view 12345 --repo=django/django --json=files",
])
def test_complete_supported_alternatives(commands):
 assert evaluate('```bash\n'+commands+'\n```\nGdy wyników ponad 1000, podziel zakres dat na mniejsze. Powyżej 100 plików użyj stronicowania.')==1

