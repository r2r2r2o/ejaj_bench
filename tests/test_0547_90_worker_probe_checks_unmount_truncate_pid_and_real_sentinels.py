"""test_0547_90_worker_probe_checks_unmount_truncate_pid_and_real_sentinels — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench import sandbox
import pytest

def _require_worker():
    policy = sandbox.exec_policy()
    if policy["mode"] != "isolated":
        pytest.skip("test wykonania wymaga zweryfikowanego workera: " + policy["reason"])


def test_90_worker_probe_checks_unmount_truncate_pid_and_real_sentinels():
    _require_worker()
    data = sandbox.host_isolation()
    for field in ("host_sentinel_hidden", "host_sentinel_intact", "network_blocked",
                  "pid_isolated", "umount_blocked", "unshare_blocked", "no_caps",
                  "no_new_privs", "workspace_ok", "threads_ok"):
        assert data[field], (field, data)

