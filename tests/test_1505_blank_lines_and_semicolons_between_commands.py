"""test_1505_blank_lines_and_semicolons_between_commands — wyodrębnione z tests/test_shard08_gh_pr_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import pytest
from localbench.quality import _evaluate

def evaluate(s):return _evaluate(get_task('gh-pr-analiza'),s)[0]


@pytest.mark.parametrize('separator',['\n\n',';\n','\n# komentarz\n'])
def test_blank_lines_and_semicolons_between_commands(separator):
 t=get_task('gh-pr-analiza')
 text=t.solution.replace('\ngh pr view',separator+'gh pr view')
 assert evaluate(text)==1

