"""test_0557_90_ci_rejects_explicit_unsafe_even_if_worker_is_available — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import subprocess

def test_90_ci_rejects_explicit_unsafe_even_if_worker_is_available(monkeypatch):
    env = {**os.environ, "LOCALBENCH_UNSAFE_EXEC": " True "}
    proc = subprocess.run(["bash", "tools/gates.sh", "--quick"], env=env,
                          capture_output=True, text=True, timeout=10)
    assert proc.returncode == 1 and "bramka nie dopuszcza trybu UNSAFE" in proc.stderr

