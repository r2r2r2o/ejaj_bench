"""test_1497_parallel_evaluations_are_independent — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest

from localbench.quality import _evaluate
from localbench.tasks import get_task

@pytest.mark.xdist_group('isolated_grader_thread_pressure')
def test_parallel_evaluations_are_independent():
 from concurrent.futures import ThreadPoolExecutor
 t=get_task('gh-znajdz-konfiguracje')
 weak='''```bash
gh api repos/pallets/flask/contents/pyproject.toml
```
?ref=x'''
 payloads=[t.solution,weak]*4
 with ThreadPoolExecutor(max_workers=8) as ex:
  results=list(ex.map(lambda p:_evaluate(t,p),payloads))
 for (score,detail),expected in zip(results,[1.,0.]*4):
  assert score==expected,(score,detail)

