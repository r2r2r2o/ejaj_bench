"""test_0602_flat_and_running_server_module_imports — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_flat_and_running_server_module_imports():
    from localbench import server_ctl

    assert server_ctl.estimate_load_s(24, 64, 20) >= 240
    port = server_ctl.free_port(19000)
    assert 19000 <= port < 19200

