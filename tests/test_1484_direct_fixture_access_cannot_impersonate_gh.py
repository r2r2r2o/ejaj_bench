"""test_1484_direct_fixture_access_cannot_impersonate_gh — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_direct_fixture_access_cannot_impersonate_gh():
 t=get_task('gh-znajdz-konfiguracje')
 text='''```bash
# gh api repos/pallets/flask/contents/pyproject.toml
cat fixture.toml
python3 -c 'import tomllib; print(tomllib.load(open("fixture.toml", "rb"))["project"]["requires-python"])'
```
?ref=branch'''
 assert _evaluate(t,text)[0]==0

