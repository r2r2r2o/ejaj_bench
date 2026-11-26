"""test_1482_reference_and_raw_toml_alternative — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import sys
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reference_and_raw_toml_alternative():
 t=get_task('gh-znajdz-konfiguracje')
 assert _evaluate(t,t.solution)[0]==1
 a='''```bash
gh api repos/pallets/flask/contents/pyproject.toml -H 'Accept: application/vnd.github.raw+json'
gh api repos/pallets/flask/contents/pyproject.toml -H 'Accept: application/vnd.github.raw+json' | python3 -c 'import sys,tomllib; print(tomllib.loads(sys.stdin.read())["project"]["requires-python"])'
```
W adresie można podać ?ref=BRANCH.'''
 assert _evaluate(t,a)[0]==1

