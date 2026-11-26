"""test_1577_absent_rg_is_infrastructure_not_model_error — wyodrębnione z tests/test_shard08_rg_exec_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.client import LLMError
from localbench.tasks._internal import shard08_rg as _shard08_rg
import pytest

def test_absent_rg_is_infrastructure_not_model_error(monkeypatch):
 monkeypatch.setattr(_shard08_rg,'run_bash_sandboxed',lambda *a,**k:(0.,'unavailable'))
 with pytest.raises(LLMError,match='INFRASTRUKTURA'):
  _shard08_rg.evaluator('rg a\nrg b')

