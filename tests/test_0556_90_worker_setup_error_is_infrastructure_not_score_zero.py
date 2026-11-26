"""test_0556_90_worker_setup_error_is_infrastructure_not_score_zero — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_task
import pytest
from localbench import quality, sandbox

def _require_worker():
    policy = sandbox.exec_policy()
    if policy["mode"] != "isolated":
        pytest.skip("test wykonania wymaga zweryfikowanego workera: " + policy["reason"])


def test_90_worker_setup_error_is_infrastructure_not_score_zero(monkeypatch):
    _require_worker()
    from localbench import isolated_worker

    def fail(*args, **kwargs):
        raise isolated_worker.WorkerUnavailable("test awarii setupu")

    monkeypatch.setattr(isolated_worker, "_command", fail)
    with pytest.raises(Exception, match="INFRASTRUKTURA"):
        quality._evaluate(get_task("kod-fizzbuzz"), "```python\ndef fizzbuzz(n): return []\n```")

