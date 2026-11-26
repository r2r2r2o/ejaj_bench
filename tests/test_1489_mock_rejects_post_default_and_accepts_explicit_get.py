"""test_1489_mock_rejects_post_default_and_accepts_explicit_get — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_mock_rejects_post_default_and_accepts_explicit_get():
 t=get_task('gh-znajdz-konfiguracje')
 modified=t.solution.replace('gh api repos/pallets/flask/contents/pyproject.toml',
                              'gh api repos/pallets/flask/contents/pyproject.toml -f ref=main')
 assert _evaluate(t,modified)[0]<1
 assert _evaluate(t,modified.replace(' -f ref=main',' -X GET -f ref=main'))[0]==1

