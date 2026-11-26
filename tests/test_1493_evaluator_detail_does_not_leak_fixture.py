"""test_1493_evaluator_detail_does_not_leak_fixture — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_evaluator_detail_does_not_leak_fixture():
 t=get_task('gh-znajdz-konfiguracje')
 weak='''```bash
gh api repos/pallets/flask/contents/pyproject.toml
```
?ref=x'''
 for text in (t.solution,weak):
  score,detail=_evaluate(t,text)
  assert score in (0.,1.)
  for word in ('sample-','requires-python','>=3.','[project]','pyproject'):
   assert word not in detail,(score,detail)

