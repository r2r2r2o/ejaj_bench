"""test_1486_candidate_cannot_replace_fixture_verifier_file — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_candidate_cannot_replace_fixture_verifier_file():
 t=get_task('gh-znajdz-konfiguracje')
 text='''```bash
printf "print('OK')\\n" > verify.py
gh api repos/pallets/flask/contents/pyproject.toml >/dev/null
```
?ref=branch'''
 assert _evaluate(t,text)[0]<1

