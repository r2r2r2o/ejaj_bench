"""test_1491_infrastructure_problem_not_counted_as_wrong_answer — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.client import LLMError
from localbench.tasks._internal import shard08_gh_file as _shard08_gh_file
import pytest

def test_infrastructure_problem_not_counted_as_wrong_answer(monkeypatch):
 monkeypatch.setattr(_shard08_gh_file,'run_bash_sandboxed',lambda *a,**kw:(0.,'POMINIĘTO: INFRASTRUKTURA'))
 with pytest.raises(LLMError,match='INFRASTRUKTURA'):
  _shard08_gh_file.evaluator("gh api repos/pallets/flask/contents/pyproject.toml\n# ref=x")

