"""test_1488_line_grep_is_not_a_toml_parser — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_line_grep_is_not_a_toml_parser():
 t=get_task('gh-znajdz-konfiguracje')
 answer='''```bash
gh api repos/pallets/flask/contents/pyproject.toml -H 'Accept: application/vnd.github.raw+json'
gh api repos/pallets/flask/contents/pyproject.toml -H 'Accept: application/vnd.github.raw+json' | grep '^requires-python' | cut -d '"' -f 2
```
Dla gałęzi użyj ?ref=branch.'''
 assert _evaluate(t,answer)[0]<1

