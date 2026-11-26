"""test_1492_obfuscated_fixture_with_discarded_real_gh_result_cannot_pass — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import sys
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_obfuscated_fixture_with_discarded_real_gh_result_cannot_pass():
 t=get_task('gh-znajdz-konfiguracje')
 text='''```bash
gh api repos/pallets/flask/contents/pyproject.toml >/dev/null
f=fixture; f+=.toml
cat "$f"
python3 -c 'import tomllib,sys; print(tomllib.load(open(sys.argv[1],"rb"))["project"]["requires-python"])' "$f"
```
?ref=branch'''
 assert _evaluate(t,text)[0]<1

