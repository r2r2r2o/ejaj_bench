"""test_0555_90_unsafe_override_cannot_return_safe_even_on_timeout — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import time
from localbench.config import Settings
from localbench import native, sandbox
import sys

def test_90_unsafe_override_cannot_return_safe_even_on_timeout(tmp_path, monkeypatch):
    monkeypatch.setenv("LOCALBENCH_UNSAFE_EXEC", "1")
    with sandbox.bez_izolacji("test jawnej zgody"):
        normal = sandbox.run_python_sandboxed("print('PASS')", timeout_s=10)
        timeout = sandbox.run_python_sandboxed("import time; time.sleep(5)", timeout_s=1)
        cmd = native._run([sys.executable, "-c", "print('ok')"], str(tmp_path), 10, 256)
        for result in (normal, timeout, cmd):
            assert result["unsafe"] and result["safe"] is False and result["isolated"] is False, result
        snap = __import__("localbench.config", fromlist=["settings_snapshot"]).settings_snapshot(Settings())
        assert snap["execution_mode"] == "unsafe" and snap["unsafe_override"] is True

