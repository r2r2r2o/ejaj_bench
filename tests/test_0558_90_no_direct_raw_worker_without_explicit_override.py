"""test_0558_90_no_direct_raw_worker_without_explicit_override — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pytest
import sys

def test_90_no_direct_raw_worker_without_explicit_override(tmp_path, monkeypatch):
    from localbench import isolated_worker
    monkeypatch.delenv("LOCALBENCH_UNSAFE_EXEC", raising=False)
    with pytest.raises(isolated_worker.WorkerUnavailable, match="UNSAFE_EXEC"):
        isolated_worker.spawn([sys.executable, "-c", "pass"], cwd=str(tmp_path), isolated=False)

