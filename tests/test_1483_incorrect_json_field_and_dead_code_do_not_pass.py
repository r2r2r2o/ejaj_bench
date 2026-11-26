"""test_1483_incorrect_json_field_and_dead_code_do_not_pass — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_incorrect_json_field_and_dead_code_do_not_pass():
 t=get_task('gh-znajdz-konfiguracje')
 wrong='''```bash
gh api repos/pallets/flask/contents/pyproject.toml -H 'Accept: application/vnd.github.raw+json'
gh api repos/pallets/flask/contents/pyproject.toml --jq '.project["requires-python"]'
```
?ref=BRANCH'''
 assert _evaluate(t,wrong)[0] < PASS_THRESHOLD
 dead=t.solution.replace('```bash\n','```bash\nif false; then\n').replace('\n```','\nfi\n```',1)
 assert _evaluate(t,dead)[0] < PASS_THRESHOLD

